"""
sniffer_engine.py
-----------------
Motor de captura: listado de interfaces, validación de filtros BPF y ciclo de
vida de AsyncSniffer.

Diseño (sección "Consideración de programación" del documento):

    hilo de captura (AsyncSniffer)            hilo principal (GUI)
    ------------------------------            ---------------------
    _alRecibirPaquete(paquete)  --put-->  queue.Queue  --extraerLote()--> QTimer

  * AsyncSniffer ejecuta sniff() en un hilo propio (threading), así la ventana
    nunca se congela.
  * El callback del sniffer es mínimo: solo mete el paquete crudo en una
    queue.Queue. Todo el análisis se hace después, en el hilo de la GUI.
  * store=False (equivalente a store=0 del programa base): Scapy no acumula
    los paquetes en su propia lista en RAM. Lo que se conserva para exportar
    a PCAP lo decide pcap_manager.py con un límite configurable.
  * La cola tiene tamaño máximo: si la GUI no alcanza a procesar una ráfaga,
    los paquetes excedentes se cuentan como descartados en lugar de llenar
    la memoria.
"""

import ctypes
import os
import platform
import queue
import re
import subprocess
import sys
import tempfile
import urllib.request

import psutil
import scapy

from scapy.all import AsyncSniffer, conf, get_working_ifaces
from scapy.arch.common import compile_filter
from scapy.error import Scapy_Exception


# Npcap (Windows). La edición gratuita NO permite redistribuir el instalador
# dentro de otra aplicación ni instalarlo en modo silencioso, por eso la
# aplicación lo descarga del sitio oficial y abre su instalador normal.
urlSitioNpcap = "https://npcap.com/"
urlDescargaNpcap = "https://npcap.com/#download"
urlInstaladorNpcapRespaldo = "https://npcap.com/dist/npcap-1.90.exe"


# Tipos de interfaz que muestra el selector de red
descripcionesTipo = {
    "inalambrica": "Wi-Fi (inalámbrica)",
    "cable": "Cable de red (Ethernet)",
    "local": "Tu propia computadora (loopback)",
    "virtual": "Red virtual (VPN, máquina virtual…)",
}
palabrasInalambrica = ("wi-fi", "wifi", "wlan", "wireless", "802.11", "inalámbrica", "inalambrica")
palabrasVirtual = ("virtual", "vmware", "vbox", "virtualbox", "hyper-v", "vethernet", "docker", "wsl",
                   "tap", "tun", "vpn", "bluetooth", "teredo", "isatap", "pseudo", "wan miniport", "veth", "br-")


class ErrorCaptura(Exception):
    """Error controlado que la interfaz gráfica puede mostrar al usuario."""


class MotorCaptura:
    """Controla la captura de paquetes en segundo plano."""

    def __init__(self, tamanoMaximoCola: int = 20000):
        self._sniffer = None
        self._colaPaquetes = queue.Queue(maxsize=tamanoMaximoCola)
        self._capturando = False
        self._interfaces = []
        self.paquetesDescartadosCola = 0

    # ------------------------------------------------------------------
    # Interfaces de red
    # ------------------------------------------------------------------

    def listarInterfaces(self) -> list:
        """Interfaces disponibles detectadas por Scapy.

        Devuelve una lista de diccionarios con el texto legible para la UI y
        el objeto NetworkInterface que se le pasa a AsyncSniffer.
        """
        try:
            conf.ifaces.reload()
        except Exception:
            pass
        interfaces = []
        for interfaz in get_working_ifaces():
            descripcion = getattr(interfaz, "description", "") or interfaz.name
            ip = getattr(interfaz, "ip", "") or ""
            mac = getattr(interfaz, "mac", "") or ""
            etiqueta = descripcion if descripcion == interfaz.name else f"{descripcion}  [{interfaz.name}]"
            if ip:
                etiqueta += f"  —  {ip}"
            interfaces.append({
                "nombre": interfaz.name,
                "descripcion": descripcion,
                "ip": ip,
                "mac": mac,
                "etiqueta": etiqueta,
                "objeto": interfaz,
            })
        interfaces.sort(key=lambda datos: (datos["ip"] == "", datos["etiqueta"].lower()))
        self._interfaces = interfaces
        return interfaces

    @staticmethod
    def clasificarInterfaz(datos: dict) -> str:
        """'inalambrica', 'cable', 'local' o 'virtual' según nombre, descripción e IP."""
        texto = f"{datos.get('nombre', '')} {datos.get('descripcion', '')}".lower()
        if datos.get("nombre") == "lo" or "loopback" in texto or str(datos.get("ip", "")).startswith("127."):
            return "local"
        if any(palabra in texto for palabra in palabrasInalambrica):
            return "inalambrica"
        if any(palabra in texto for palabra in palabrasVirtual):
            return "virtual"
        return "cable"

    @staticmethod
    def leerContadoresInterfaces() -> dict:
        """Contadores del sistema operativo por interfaz (no requiere capturar).

        Sirve para mostrar en el selector qué red tiene tráfico en este momento.
        """
        try:
            contadores = psutil.net_io_counters(pernic=True)
        except Exception:
            return {}
        return {
            nombre: {
                "bytesRecibidos": valores.bytes_recv,
                "bytesEnviados": valores.bytes_sent,
                "paquetes": valores.packets_recv + valores.packets_sent,
            }
            for nombre, valores in contadores.items()
        }

    @staticmethod
    def contadoresDe(datosInterfaz: dict, contadores: dict) -> dict | None:
        """Busca los contadores de una interfaz por su nombre o su descripción."""
        for clave in (datosInterfaz.get("nombre"), datosInterfaz.get("descripcion")):
            if clave and clave in contadores:
                return contadores[clave]
        return None

    def indiceInterfazPorDefecto(self) -> int:
        """Posición de la interfaz que Scapy usa por defecto (conf.iface)."""
        nombrePorDefecto = getattr(conf.iface, "name", str(conf.iface))
        for indice, datos in enumerate(self._interfaces):
            if datos["nombre"] == nombrePorDefecto:
                return indice
        return 0

    # ------------------------------------------------------------------
    # Filtros BPF
    # ------------------------------------------------------------------

    @staticmethod
    def validarFiltro(filtroBpf: str, interfaz=None) -> tuple:
        """Compila el filtro con libpcap/Npcap antes de iniciar la captura.

        Devuelve (esValido, mensaje). Un filtro vacío siempre es válido.
        """
        filtroBpf = (filtroBpf or "").strip()
        if not filtroBpf:
            return True, "Sin filtro: se captura todo el tráfico."
        try:
            # linktype=1 (Ethernet) evita abrir la tarjeta solo para validar
            compile_filter(filtroBpf, linktype=1)
            return True, f"Filtro BPF válido: {filtroBpf}"
        except ImportError:
            # Sin libpcap/Npcap no se puede precompilar; la propia captura
            # reportará el error si el filtro está mal escrito.
            return True, "No se pudo precompilar el filtro (libpcap/Npcap no disponible)."
        except Scapy_Exception as error:
            return False, f"Filtro BPF inválido «{filtroBpf}»:\n{error}"

    # ------------------------------------------------------------------
    # Ciclo de vida de la captura
    # ------------------------------------------------------------------

    def iniciar(self, interfaz, filtroBpf: str = "", modoPromiscuo: bool = True) -> None:
        """Arranca AsyncSniffer en segundo plano.

        interfaz: diccionario devuelto por listarInterfaces() o nombre (str).
        """
        if self._capturando:
            raise ErrorCaptura("Ya hay una captura en curso.")

        esValido, mensaje = self.validarFiltro(filtroBpf)
        if not esValido:
            raise ErrorCaptura(mensaje)

        objetoInterfaz = interfaz["objeto"] if isinstance(interfaz, dict) else interfaz
        self.vaciarCola()
        self.paquetesDescartadosCola = 0

        self._sniffer = AsyncSniffer(
            iface=objetoInterfaz,
            filter=(filtroBpf or "").strip() or None,
            prn=self._alRecibirPaquete,
            store=False,              # igual que store=0 en sniffer.py
            promisc=modoPromiscuo,
        )
        try:
            self._sniffer.start()
        except Exception as error:
            self._sniffer = None
            raise ErrorCaptura(self.traducirError(error)) from error
        self._capturando = True

    def detener(self) -> None:
        """Detiene AsyncSniffer de forma segura (aunque ya haya terminado)."""
        sniffer, self._sniffer = self._sniffer, None
        self._capturando = False
        if sniffer is None:
            return
        try:
            if sniffer.running:
                sniffer.stop(join=True)
        except Exception:
            # Si el hilo ya murió por un error, stop() lo vuelve a lanzar;
            # ese error ya se reportó con revisarError().
            pass

    def estaCapturando(self) -> bool:
        return self._capturando

    def revisarError(self) -> str | None:
        """Si el hilo de captura terminó por un error, lo devuelve como texto.

        Se llama periódicamente desde el QTimer de la interfaz.
        """
        if not self._capturando or self._sniffer is None:
            return None
        hilo = getattr(self._sniffer, "thread", None)
        if hilo is not None and not hilo.is_alive():
            error = getattr(self._sniffer, "exception", None)
            self.detener()
            if error is not None:
                return self.traducirError(error)
            return "La captura terminó inesperadamente."
        return None

    # ------------------------------------------------------------------
    # Comunicación hilo de captura -> GUI
    # ------------------------------------------------------------------

    def _alRecibirPaquete(self, paquete) -> None:
        """Callback de Scapy: trabajo mínimo para no frenar la captura."""
        try:
            self._colaPaquetes.put_nowait(paquete)
        except queue.Full:
            self.paquetesDescartadosCola += 1

    def extraerLote(self, maximoPaquetes: int = 300) -> list:
        """Saca hasta maximoPaquetes de la cola sin bloquear."""
        lote = []
        while len(lote) < maximoPaquetes:
            try:
                lote.append(self._colaPaquetes.get_nowait())
            except queue.Empty:
                break
        return lote

    def paquetesPendientes(self) -> int:
        return self._colaPaquetes.qsize()

    def vaciarCola(self) -> None:
        while True:
            try:
                self._colaPaquetes.get_nowait()
            except queue.Empty:
                break

    # ------------------------------------------------------------------
    # Entorno (permisos y Npcap)
    # ------------------------------------------------------------------

    @staticmethod
    def esAdministrador() -> bool:
        try:
            if os.name == "nt":
                return bool(ctypes.windll.shell32.IsUserAnAdmin())
            return os.geteuid() == 0
        except Exception:
            return False

    @staticmethod
    def verificarEntorno() -> list:
        """Advertencias a mostrar al abrir la aplicación."""
        advertencias = []
        # La falta de Npcap se atiende aparte con su propio asistente
        if not MotorCaptura.esAdministrador():
            advertencias.append(
                "La aplicación no se está ejecutando como Administrador "
                "(o con sudo). La captura puede fallar por falta de permisos."
            )
        return advertencias

    # ------------------------------------------------------------------
    # Npcap: detección, descarga desde npcap.com e instalación
    # ------------------------------------------------------------------

    @staticmethod
    def esWindows() -> bool:
        return sys.platform.startswith("win")

    @staticmethod
    def npcapDisponible() -> bool:
        """En Windows, Scapy activa conf.use_pcap solo si encontró Npcap."""
        if not MotorCaptura.esWindows():
            return True
        return bool(conf.use_pcap)

    @staticmethod
    def obtenerUrlInstaladorNpcap() -> str:
        """Busca en npcap.com el enlace del instalador más reciente."""
        try:
            peticion = urllib.request.Request(urlSitioNpcap, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(peticion, timeout=15) as respuesta:
                html = respuesta.read().decode("utf-8", errors="replace")
            coincidencia = re.search(r"(?:https://npcap\.com/)?dist/npcap-[\d.]+\.exe", html)
            if coincidencia:
                enlace = coincidencia.group(0)
                return enlace if enlace.startswith("http") else urlSitioNpcap + enlace
        except Exception:
            pass
        return urlInstaladorNpcapRespaldo

    @staticmethod
    def descargarInstaladorNpcap(alProgresar=None) -> str:
        """Descarga el instalador oficial a la carpeta temporal y devuelve su ruta.

        alProgresar(porcentaje: int) se llama mientras avanza la descarga.
        """
        url = MotorCaptura.obtenerUrlInstaladorNpcap()
        rutaDestino = os.path.join(tempfile.gettempdir(), url.rsplit("/", 1)[-1])
        peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(peticion, timeout=30) as respuesta, open(rutaDestino, "wb") as archivo:
            total = int(respuesta.headers.get("Content-Length") or 0)
            descargado = 0
            while True:
                bloque = respuesta.read(64 * 1024)
                if not bloque:
                    break
                archivo.write(bloque)
                descargado += len(bloque)
                if alProgresar and total:
                    alProgresar(int(descargado * 100 / total))
        return rutaDestino

    @staticmethod
    def npcapInstaladoEnSistema() -> bool:
        """Comprueba en disco si el controlador de Npcap ya quedó instalado."""
        if not MotorCaptura.esWindows():
            return True
        carpetaSistema = os.environ.get("SystemRoot", r"C:\Windows")
        return os.path.exists(os.path.join(carpetaSistema, "System32", "Npcap", "wpcap.dll"))

    @staticmethod
    def ejecutarInstaladorNpcap(rutaInstalador: str):
        """Abre el asistente de instalación de Npcap.

        Devuelve el proceso del instalador (para saber cuándo termina) o None si
        hubo que lanzarlo con ShellExecute para pedir permisos de administrador.
        """
        if not MotorCaptura.esWindows():
            raise ErrorCaptura("Npcap solo se instala en Windows.")
        try:
            return subprocess.Popen([rutaInstalador])
        except OSError:
            resultado = ctypes.windll.shell32.ShellExecuteW(None, "runas", rutaInstalador, None, None, 1)
            if resultado <= 32:
                raise ErrorCaptura("No se pudo abrir el instalador de Npcap.")
            return None

    def diagnosticar(self) -> list:
        """Lista de (concepto, valor, correcto) para comprobar el entorno de captura.

        El documento pide verificar que Scapy detecte las interfaces y que Npcap funcione.
        """
        resultado = [
            ("Sistema operativo", f"{platform.system()} {platform.release()}", True),
            ("Python", platform.python_version(), True),
            ("Scapy", getattr(scapy, "__version__", "desconocida"), True),
        ]
        if self.esWindows():
            resultado.append(("Npcap", "funcionando" if self.npcapDisponible() else
                              ("instalado, falta reiniciar" if self.npcapInstaladoEnSistema() else "no instalado"),
                              self.npcapDisponible()))
        else:
            resultado.append(("libpcap", "disponible" if conf.use_pcap or os.name != "nt" else "no disponible", True))
        resultado.append(("Permisos de administrador", "sí" if self.esAdministrador() else "no", self.esAdministrador()))
        interfaces = self._interfaces or self.listarInterfaces()
        resultado.append(("Interfaces detectadas por Scapy", str(len(interfaces)), bool(interfaces)))
        nombrePorDefecto = getattr(conf.iface, "description", "") or getattr(conf.iface, "name", str(conf.iface))
        resultado.append(("Interfaz por defecto", nombrePorDefecto, True))
        for datos in interfaces:
            resultado.append(("  • " + datos["descripcion"], f"{datos['ip'] or 'sin IP'}  ·  {datos['mac'] or 'sin MAC'}", True))
        return resultado

    @staticmethod
    def traducirError(error: Exception) -> str:
        texto = str(error) or error.__class__.__name__
        if isinstance(error, PermissionError) or "permission" in texto.lower() or "Operation not permitted" in texto:
            return ("Permiso denegado. Ejecuta la aplicación como Administrador "
                    "(Windows) o con sudo (Linux).")
        if "filter" in texto.lower() or "syntax" in texto.lower():
            return f"El filtro BPF no es válido para esta interfaz:\n{texto}"
        if "winpcap" in texto.lower() or "npcap" in texto.lower() or "libpcap" in texto.lower():
            return f"Npcap/libpcap no está disponible:\n{texto}"
        return f"Error de captura: {texto}"
