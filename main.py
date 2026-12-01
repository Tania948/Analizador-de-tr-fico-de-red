"""
main.py
-------
Punto de entrada del "Analizador de tráfico de red Sniffer".

Organización del proyecto:
  * ui/      -> lo visual, hecho en Qt Creator (.ui con su hoja de estilos) y su
               versión compilada (ui_*.py, recursos_rc.py).
  * vistas/  -> comportamiento de la interfaz (escritorio de ventanas, selector
               de red, gráficas, destellos).
  * core/    -> la lógica de red (captura con Scapy, análisis, PCAP, Npcap).

Este archivo crea la QApplication, muestra la pantalla de carga y coordina la
ventana principal con los módulos de core/:
        MotorCaptura       -> interfaces, AsyncSniffer, queue.Queue y Npcap
        AnalizadorPaquetes -> disección por capas y formato Hex/ASCII
        GestorPcap         -> búfer acotado y exportación .pcap
Un QTimer (equivalente a root.after() de Tkinter) vacía la cola de paquetes
cada 100 ms desde el hilo principal. Las tareas que tardan (cargar Scapy,
listar interfaces, guardar PCAP, descargar Npcap) se hacen en un QThread.

Ejecución:  python main.py   (como Administrador en Windows / con sudo en Linux)
"""

import ctypes
import sys
import time
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import (
    QAbstractTableModel,
    QLibraryInfo,
    QLocale,
    QModelIndex,
    QProcess,
    Qt,
    QThread,
    QTimer,
    QTranslator,
    QUrl,
    Signal,
)
from PySide6.QtGui import QBrush, QColor, QDesktopServices, QFont, QFontDatabase, QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QProgressDialog,
    QTreeWidgetItem,
    QWidget,
)

from ui.ui_mainwindow import Ui_VentanaPrincipal
from ui.ui_pantalla_carga import Ui_PantallaCarga
from vistas.destellos import CapaDestellos
from vistas.escritorio import EscritorioRetro, repulir
from vistas.graficas import GraficaActividad, GraficaProtocolos
from vistas.selector_red import DialogoSelectorRed, formatearBytes


# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------

nombreAplicacion = "Analizador de tráfico de red Sniffer"
versionAplicacion = "2.0"

# Filtros BPF mínimos que pide el documento del proyecto (Módulo 2).
# Las direcciones IP de ejemplo se sustituyen por la IP de la interfaz elegida.
filtrosPredefinidos = [
    ("Todo el tráfico (sin filtro)", ""),
    ("HTTP — tcp port 80", "tcp port 80"),
    ("HTTPS — tcp port 443", "tcp port 443"),
    ("DNS — udp port 53", "udp port 53"),
    ("ICMP — icmp", "icmp"),
    ("TCP — tcp", "tcp"),
    ("UDP — udp", "udp"),
    ("IP específica — host …", "host {ip}"),
    ("Red específica — net …/24", "net {red}/24"),
    ("Puerto específico — port 443", "port 443"),
]

ordenProtocolos = ["TCP", "UDP", "ICMP", "DNS", "HTTP", "HTTPS", "ARP", "IPv6", "Otro"]

intervaloActualizacionMs = 100      # cada cuánto se vacía la cola (ms)
tiempoMaximoPorCicloSeg = 0.05      # tiempo máximo de trabajo por ciclo del QTimer
tamanoLoteCola = 250                # paquetes que se sacan de la cola por iteración
duracionMinimaCargaSeg = 1.6        # para que la pantalla de carga no sea un parpadeo


def obtenerCarpetaBase() -> Path:
    """Carpeta del proyecto (o del .exe cuando se empaqueta con PyInstaller)."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def expandirFiltro(expresion: str, interfaz: dict | None) -> str:
    """Sustituye {ip} y {red} de los filtros predefinidos por los de la interfaz elegida."""
    ip = (interfaz or {}).get("ip") or "192.168.1.10"
    red = ".".join(ip.split(".")[:3] + ["0"]) if ip.count(".") == 3 else "192.168.1.0"
    return expresion.format(ip=ip, red=red)


# ---------------------------------------------------------------------------
# Tareas en segundo plano
# ---------------------------------------------------------------------------

class HiloTarea(QThread):
    """Ejecuta una función en otro hilo y avisa a la GUI con señales.

    Si conProgreso=True, la función recibe como primer argumento una función
    reportar(porcentaje, mensaje) para informar su avance.
    """

    progreso = Signal(int, str)
    terminado = Signal(object)
    fallo = Signal(str)

    def __init__(self, funcion, *argumentos, conProgreso: bool = False, padre=None):
        super().__init__(padre)
        self._funcion = funcion
        self._argumentos = argumentos
        self._conProgreso = conProgreso

    def reportar(self, porcentaje: int, mensaje: str = "") -> None:
        self.progreso.emit(int(porcentaje), mensaje)

    def run(self) -> None:
        try:
            argumentos = (self.reportar, *self._argumentos) if self._conProgreso else self._argumentos
            self.terminado.emit(self._funcion(*argumentos))
        except Exception as error:
            self.fallo.emit(str(error) or error.__class__.__name__)


def cargarAplicacion(reportar) -> dict:
    """Trabajo pesado del arranque (se ejecuta en un HiloTarea)."""
    reportar(8, "Cargando Scapy…")
    import core  # noqa: F401  (Scapy tarda 1-3 s en importarse)

    reportar(55, "Detectando interfaces de red…")
    motor = core.MotorCaptura()
    advertencias = []
    try:
        interfaces = motor.listarInterfaces()
    except Exception as error:
        interfaces = []
        advertencias.append(f"No se pudieron listar las interfaces: {error}")

    reportar(85, "Revisando permisos y Npcap…")
    advertencias += core.MotorCaptura.verificarEntorno()
    npcapDisponible = core.MotorCaptura.npcapDisponible()

    reportar(100, "¡Listo!")
    return {
        "motor": motor,
        "interfaces": interfaces,
        "advertencias": advertencias,
        "npcapDisponible": npcapDisponible,
    }


# ---------------------------------------------------------------------------
# Modelo de la tabla de paquetes
# ---------------------------------------------------------------------------

class ModeloTablaPaquetes(QAbstractTableModel):
    """Modelo de solo lectura para la tabla (más ligero que QTableWidget).

    Mantiene como máximo 'limiteFilas' filas: las más antiguas se eliminan,
    igual que en GestorPcap, para que la memoria no crezca sin control.
    Los colores de fondo por protocolo vienen del .ui (propiedades fondoTCP, fondoUDP…).
    """

    columnas = [
        ("No.", "numero"),
        ("Tiempo", "tiempo"),
        ("MAC origen", "macOrigen"),
        ("MAC destino", "macDestino"),
        ("IP origen", "ipOrigen"),
        ("IP destino", "ipDestino"),
        ("Protocolo", "protocolo"),
        ("Puerto origen", "puertoOrigen"),
        ("Puerto destino", "puertoDestino"),
        ("Longitud", "longitud"),
        ("Info", "info"),
    ]

    columnasNumericas = {"numero", "puertoOrigen", "puertoDestino", "longitud"}

    def __init__(self, coloresFondo: dict, colorProtocolo: str, limiteFilas: int = 10000, padre=None):
        super().__init__(padre)
        self._filas = []
        self._limiteFilas = limiteFilas
        self._pinceles = {clave: QBrush(QColor(color)) for clave, color in coloresFondo.items() if color}
        self._colorProtocolo = QBrush(QColor(colorProtocolo or "#89235B"))
        self._fuenteProtocolo = QFont()
        self._fuenteProtocolo.setBold(True)

    # --- API de QAbstractTableModel ---

    def rowCount(self, padre=QModelIndex()) -> int:
        return 0 if padre.isValid() else len(self._filas)

    def columnCount(self, padre=QModelIndex()) -> int:
        return 0 if padre.isValid() else len(self.columnas)

    def headerData(self, seccion, orientacion, rol=Qt.DisplayRole):
        if rol == Qt.DisplayRole and orientacion == Qt.Horizontal:
            return self.columnas[seccion][0]
        return None

    def data(self, indice, rol=Qt.DisplayRole):
        if not indice.isValid():
            return None
        fila = self._filas[indice.row()]
        clave = self.columnas[indice.column()][1]
        if rol == Qt.DisplayRole:
            return str(fila.get(clave, ""))
        if rol == Qt.BackgroundRole:
            return self._pinceles.get(fila["protocolo"])
        if rol == Qt.ForegroundRole and clave == "protocolo":
            return self._colorProtocolo
        if rol == Qt.FontRole and clave == "protocolo":
            return self._fuenteProtocolo
        if rol == Qt.TextAlignmentRole and clave in self.columnasNumericas:
            return int(Qt.AlignRight | Qt.AlignVCenter)
        if rol == Qt.ToolTipRole and clave == "info":
            return fila.get("info", "")
        return None

    # --- Operaciones propias ---

    def agregarFilas(self, filasNuevas: list) -> None:
        if not filasNuevas:
            return
        inicio = len(self._filas)
        self.beginInsertRows(QModelIndex(), inicio, inicio + len(filasNuevas) - 1)
        self._filas.extend(filasNuevas)
        self.endInsertRows()
        self._recortar()

    def establecerLimite(self, limiteFilas: int) -> None:
        self._limiteFilas = max(1, int(limiteFilas))
        self._recortar()

    def _recortar(self) -> None:
        sobrantes = len(self._filas) - self._limiteFilas
        if sobrantes > 0:
            self.beginRemoveRows(QModelIndex(), 0, sobrantes - 1)
            del self._filas[:sobrantes]
            self.endRemoveRows()

    def numeroEnFila(self, fila: int) -> int | None:
        if 0 <= fila < len(self._filas):
            return self._filas[fila]["numero"]
        return None

    def limpiar(self) -> None:
        self.beginResetModel()
        self._filas.clear()
        self.endResetModel()


# ---------------------------------------------------------------------------
# Pantalla de carga
# ---------------------------------------------------------------------------

class PantallaCarga(QWidget):

    def __init__(self):
        super().__init__(None, Qt.SplashScreen | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.ui = Ui_PantallaCarga()
        self.ui.setupUi(self)
        self.destellos = CapaDestellos(self)

    def centrar(self) -> None:
        pantalla = QApplication.primaryScreen().availableGeometry()
        self.move(pantalla.center() - self.rect().center())

    def mostrarProgreso(self, porcentaje: int, mensaje: str) -> None:
        self.ui.barraProgreso.setValue(porcentaje)
        if mensaje:
            self.ui.lblMensajeCarga.setText(mensaje)


# ---------------------------------------------------------------------------
# Ventana principal (coordinador GUI <-> motor)
# ---------------------------------------------------------------------------

class VentanaPrincipal(QMainWindow):

    def __init__(self, datosCarga: dict):
        super().__init__()
        from core import AnalizadorPaquetes, ErrorCaptura, GestorPcap  # ya cargado por la pantalla de carga

        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)
        self.claseErrorCaptura = ErrorCaptura

        # Módulos de lógica
        self.motorCaptura = datosCarga["motor"]
        self.analizador = AnalizadorPaquetes()
        self.gestorPcap = GestorPcap(self.ui.spnLimiteMemoria.value())
        self.advertenciasIniciales = datosCarga.get("advertencias", [])
        self.npcapDisponible = datosCarga.get("npcapDisponible", True)

        # Estado de la sesión de captura
        self.interfaces = []
        self.totalCapturados = 0
        self.totalBytes = 0
        self.paquetesEnSegundo = 0
        self.inicioCaptura = None
        self.duracionAcumulada = 0.0
        self.tiempoInicial = None
        self.conteoProtocolos = {}
        self.numeroSeleccionado = None
        self.filtroActivo = ""
        self.hilosActivos = set()

        # Efectos visuales (solo presentación)
        self.destellos = CapaDestellos(self)
        self.pixmapCorazon = QPixmap(":/iconos/corazon.png")
        self.pixmapCorazonVacio = QPixmap(":/iconos/corazon_vacio.png")
        self.corazonLleno = False
        self.temporizadorCorazon = QTimer(self)
        self.temporizadorCorazon.setInterval(450)
        self.temporizadorCorazon.timeout.connect(self.latirCorazon)
        self.temporizadorMensaje = QTimer(self)
        self.temporizadorMensaje.setSingleShot(True)
        self.temporizadorMensaje.timeout.connect(lambda: self.ui.lblMensaje.setText(""))

        self.prepararEscritorio()
        self.prepararTabla()
        self.prepararEstadisticas()
        self.prepararFiltros()
        self.conectarSenales()
        self.llenarInterfaces(datosCarga.get("interfaces", []))

        # QTimer = root.after() de Tkinter: revisa la cola desde el hilo GUI
        self.temporizador = QTimer(self)
        self.temporizador.setInterval(intervaloActualizacionMs)
        self.temporizador.timeout.connect(self.procesarCola)
        self.temporizadorEstadisticas = QTimer(self)
        self.temporizadorEstadisticas.setInterval(1000)
        self.temporizadorEstadisticas.timeout.connect(self.actualizarEstadisticas)

        self.actualizarControles()
        self.actualizarMemoria()

    def showEvent(self, evento) -> None:
        super().showEvent(evento)
        if not getattr(self, "_yaMostrada", False):
            self._yaMostrada = True
            QTimer.singleShot(0, lambda: self.escritorio.ordenar(forzar=True))
            QTimer.singleShot(250, self.alMostrarsePorPrimeraVez)

    def alMostrarsePorPrimeraVez(self) -> None:
        self.destellos.lanzar(self.ui.lblLogo, cantidad=8)
        self.destellos.lanzar(self.ui.lblTituloApp, cantidad=6)
        if not self.npcapDisponible:
            QTimer.singleShot(500, self.ofrecerInstalarNpcap)
            return
        QTimer.singleShot(450, lambda: self.abrirSelectorRed(automatico=True))

    # ------------------------------------------------------------------
    # Preparación de la interfaz
    # ------------------------------------------------------------------

    def prepararEscritorio(self) -> None:
        """Convierte las páginas de 'pilaPaneles' en ventanas del escritorio."""
        ui = self.ui
        ui.pilaPaneles.hide()
        self.escritorio = EscritorioRetro(ui.areaEscritorio, ui.contenedorChips, ui.menuVer, self)
        paneles = [
            ("configuracion", "Configuracion", "superior", 1, 720, 150),
            ("paquetes", "Paquetes", "media", 1, 420, 160),
            ("detalles", "Detalles", "inferior", 34, 280, 150),
            ("payload", "Payload", "inferior", 40, 300, 150),
            ("estadisticas", "Estadisticas", "inferior", 26, 260, 150),
        ]
        for clave, sufijo, fila, peso, anchoMinimo, altoMinimo in paneles:
            self.escritorio.agregarPanel(
                clave,
                getattr(ui, f"lblTitulo{sufijo}").text(),
                getattr(ui, f"panel{sufijo}"),
                getattr(ui, f"barra{sufijo}"),
                getattr(ui, f"btnMinimizar{sufijo}"),
                getattr(ui, f"btnMaximizar{sufijo}"),
                getattr(ui, f"btnCerrar{sufijo}"),
                f":/iconos/panel_{clave}.png",
                fila=fila, peso=peso, anchoMinimo=anchoMinimo, altoMinimo=altoMinimo,
            )
        ui.btnInicio.setMenu(ui.menuVer)

    def prepararTabla(self) -> None:
        tabla = self.ui.tblPaquetes
        coloresFondo = {protocolo: tabla.property(f"fondo{protocolo}") for protocolo in ordenProtocolos}
        self.modeloTabla = ModeloTablaPaquetes(coloresFondo, tabla.property("colorProtocolo"),
                                               self.ui.spnLimiteMemoria.value(), self)
        tabla.setModel(self.modeloTabla)
        encabezado = tabla.horizontalHeader()
        anchos = [60, 118, 132, 132, 116, 116, 84, 116, 124, 80]
        for columna, ancho in enumerate(anchos):
            encabezado.resizeSection(columna, ancho)
        encabezado.setSectionResizeMode(QHeaderView.Interactive)
        encabezado.setStretchLastSection(True)
        encabezado.setHighlightSections(False)

        arbol = self.ui.arbolDetalles
        arbol.header().setSectionResizeMode(0, QHeaderView.Interactive)
        arbol.header().resizeSection(0, 240)

    def prepararEstadisticas(self) -> None:
        contenedor = self.ui.contenedorProtocolos
        self.coloresProtocolo = {p: contenedor.property(f"color{p}") or "#C9B4C0" for p in ordenProtocolos}
        self.graficaProtocolos = GraficaProtocolos()
        contenedor.layout().addWidget(self.graficaProtocolos)
        self.graficaRitmo = GraficaActividad(muestras=60)
        self.ui.contenedorActividad.layout().addWidget(self.graficaRitmo)
        self.actualizarEstadisticas(contarSegundo=False)

    def prepararFiltros(self) -> None:
        for texto, expresion in filtrosPredefinidos:
            self.ui.cmbFiltroPredefinido.addItem(texto, expresion)

    def conectarSenales(self) -> None:
        ui = self.ui
        ui.btnIniciar.clicked.connect(self.iniciarCaptura)
        ui.btnDetener.clicked.connect(self.detenerCaptura)
        ui.btnLimpiar.clicked.connect(self.limpiarCaptura)
        ui.btnGuardarPcap.clicked.connect(self.guardarPcap)
        ui.btnActualizarInterfaces.clicked.connect(self.recargarInterfaces)
        ui.btnElegirRed.clicked.connect(lambda: self.abrirSelectorRed())
        ui.btnValidarFiltro.clicked.connect(self.validarFiltroManual)
        ui.cmbFiltroPredefinido.activated.connect(self.aplicarFiltroPredefinido)
        ui.cmbInterfaz.currentIndexChanged.connect(lambda _indice: self.actualizarRedActual())
        ui.txtFiltro.textEdited.connect(self.alEditarFiltro)
        ui.txtFiltro.returnPressed.connect(self.iniciarCaptura)
        ui.spnLimiteMemoria.valueChanged.connect(self.cambiarLimiteMemoria)
        ui.chkTramaCompleta.toggled.connect(self.refrescarPayload)
        ui.tblPaquetes.selectionModel().currentRowChanged.connect(self.alSeleccionarFila)

        ui.actionElegirRed.triggered.connect(lambda: self.abrirSelectorRed())
        ui.actionGuardarPcap.triggered.connect(self.guardarPcap)
        ui.actionSalir.triggered.connect(self.close)
        ui.actionIniciar.triggered.connect(self.iniciarCaptura)
        ui.actionDetener.triggered.connect(self.detenerCaptura)
        ui.actionLimpiar.triggered.connect(self.limpiarCaptura)
        ui.actionOrdenarVentanas.triggered.connect(lambda: self.escritorio.ordenar(forzar=True))
        ui.actionGuiaRapida.triggered.connect(self.mostrarGuiaRapida)
        ui.actionDiagnostico.triggered.connect(self.mostrarDiagnostico)
        ui.actionAcercaDe.triggered.connect(self.mostrarAcercaDe)

    def ejecutarEnSegundoPlano(self, hilo: HiloTarea) -> HiloTarea:
        """Arranca un HiloTarea y conserva la referencia mientras trabaja."""
        self.hilosActivos.add(hilo)
        hilo.finished.connect(lambda: self.hilosActivos.discard(hilo))
        hilo.start()
        return hilo

    def mostrarMensaje(self, texto: str, duracionMs: int = 5000) -> None:
        self.ui.lblMensaje.setText(texto)
        if duracionMs:
            self.temporizadorMensaje.start(duracionMs)
        else:
            self.temporizadorMensaje.stop()

    # ------------------------------------------------------------------
    # Interfaces de red y filtros
    # ------------------------------------------------------------------

    def llenarInterfaces(self, interfaces: list) -> None:
        self.interfaces = interfaces
        combo = self.ui.cmbInterfaz
        combo.blockSignals(True)
        combo.clear()
        for datos in self.interfaces:
            combo.addItem(datos["etiqueta"])
            combo.setItemData(combo.count() - 1, f"MAC: {datos['mac'] or '-'}\nIP: {datos['ip'] or '-'}", Qt.ToolTipRole)
        if self.interfaces:
            combo.setCurrentIndex(self.motorCaptura.indiceInterfazPorDefecto())
        else:
            combo.addItem("(No se detectaron interfaces — ¿Npcap instalado?)")
        combo.blockSignals(False)
        self.actualizarRedActual()
        self.actualizarControles()

    def recargarInterfaces(self) -> None:
        """Vuelve a detectar las interfaces sin congelar la ventana."""
        self.ui.btnActualizarInterfaces.setEnabled(False)
        self.ui.cmbInterfaz.setEnabled(False)
        self.mostrarMensaje("Detectando interfaces de red…", 0)
        self.destellos.iniciarContinuo(self.ui.cmbInterfaz)

        hilo = HiloTarea(self.motorCaptura.listarInterfaces)
        hilo.terminado.connect(self.alRecargarInterfaces)
        hilo.fallo.connect(self.alFallarRecargaInterfaces)
        self.ejecutarEnSegundoPlano(hilo)

    def alRecargarInterfaces(self, interfaces: list) -> None:
        self.destellos.detenerContinuo()
        self.llenarInterfaces(interfaces)
        self.mostrarMensaje(f"Se detectaron {len(interfaces)} interfaces.")

    def alFallarRecargaInterfaces(self, mensaje: str) -> None:
        self.destellos.detenerContinuo(rafagaFinal=False)
        self.llenarInterfaces([])
        QMessageBox.critical(self, "Interfaces de red", f"No se pudieron listar las interfaces:\n{mensaje}")

    def interfazSeleccionada(self) -> dict | None:
        indice = self.ui.cmbInterfaz.currentIndex()
        if 0 <= indice < len(self.interfaces):
            return self.interfaces[indice]
        return None

    def abrirSelectorRed(self, automatico: bool = False) -> None:
        """Pantalla de tarjetas para elegir la red (al abrir el programa y desde 'Elegir red')."""
        if self.motorCaptura.estaCapturando():
            if automatico:
                return
            QMessageBox.information(self, "Elegir red", "Detén la captura actual para cambiar de red.")
            return
        dialogo = DialogoSelectorRed(self.motorCaptura, self.interfaces, filtrosPredefinidos,
                                     self.ui.cmbInterfaz.currentIndex(), self)
        dialogo.move(self.geometry().center() - dialogo.rect().center())
        if dialogo.exec() != DialogoSelectorRed.Accepted or not dialogo.resultado:
            return
        indice, expresion, iniciar = dialogo.resultado
        self.ui.cmbInterfaz.setCurrentIndex(indice)
        for posicion in range(self.ui.cmbFiltroPredefinido.count()):
            if self.ui.cmbFiltroPredefinido.itemData(posicion) == expresion:
                self.ui.cmbFiltroPredefinido.setCurrentIndex(posicion)
        self.ui.txtFiltro.setText(expandirFiltro(expresion, self.interfazSeleccionada()))
        self.marcarFiltroValido(True)
        self.actualizarRedActual()
        self.destellos.lanzar(self.ui.lblRedActual, cantidad=6)
        if iniciar:
            self.iniciarCaptura()

    def actualizarRedActual(self) -> None:
        interfaz = self.interfazSeleccionada()
        if interfaz is None:
            self.ui.lblRedActual.setText("Sin red elegida")
        elif self.motorCaptura.estaCapturando():
            self.ui.lblRedActual.setText(f"Analizando: {interfaz['nombre']}")
        else:
            self.ui.lblRedActual.setText(f"Red: {interfaz['nombre']}  ·  {interfaz['ip'] or 'sin IP'}")
        self.ui.lblRedActual.setToolTip(interfaz["etiqueta"] if interfaz else "")

    def aplicarFiltroPredefinido(self, indice: int) -> None:
        expresion = self.ui.cmbFiltroPredefinido.itemData(indice) or ""
        self.ui.txtFiltro.setText(expandirFiltro(expresion, self.interfazSeleccionada()))
        self.marcarFiltroValido(True)

    def alEditarFiltro(self, _texto: str) -> None:
        self.ui.cmbFiltroPredefinido.setCurrentIndex(0)
        self.marcarFiltroValido(True)

    def marcarFiltroValido(self, esValido: bool) -> None:
        self.ui.txtFiltro.setProperty("valido", "true" if esValido else "false")
        repulir(self.ui.txtFiltro)

    def validarFiltroManual(self) -> None:
        esValido, mensaje = self.motorCaptura.validarFiltro(self.ui.txtFiltro.text())
        self.marcarFiltroValido(esValido)
        if esValido:
            self.destellos.lanzar(self.ui.txtFiltro, cantidad=5)
            self.mostrarMensaje(mensaje)
        else:
            QMessageBox.warning(self, "Filtro BPF", mensaje)

    # ------------------------------------------------------------------
    # Control de la captura
    # ------------------------------------------------------------------

    def iniciarCaptura(self) -> None:
        if self.motorCaptura.estaCapturando():
            return
        interfaz = self.interfazSeleccionada()
        if interfaz is None:
            QMessageBox.warning(self, "Captura", "Selecciona una interfaz de red válida.")
            return

        filtroBpf = self.ui.txtFiltro.text().strip()
        esValido, mensaje = self.motorCaptura.validarFiltro(filtroBpf)
        if not esValido:
            self.marcarFiltroValido(False)
            QMessageBox.warning(self, "Filtro BPF", mensaje)
            return

        if self.gestorPcap.contar() > 0:
            respuesta = QMessageBox.question(
                self, "Nueva captura",
                "Iniciar una nueva captura borrará los paquetes actuales.\n"
                "Si los necesitas, guárdalos antes como PCAP.\n\n¿Continuar?",
            )
            if respuesta != QMessageBox.Yes:
                return
        self.limpiarCaptura()

        try:
            self.motorCaptura.iniciar(interfaz, filtroBpf, self.ui.chkPromiscuo.isChecked())
        except self.claseErrorCaptura as error:
            self.establecerEstado("error", "Error")
            QMessageBox.critical(self, "No se pudo iniciar la captura", str(error))
            self.actualizarControles()
            return

        self.filtroActivo = filtroBpf
        self.inicioCaptura = time.monotonic()
        self.temporizador.start()
        self.temporizadorEstadisticas.start()
        self.establecerEstado("capturando", "Capturando")
        self.destellos.lanzar(self.ui.lblEstado, cantidad=8)
        self.mostrarMensaje(f"Capturando en {interfaz['nombre']}  ·  filtro: {filtroBpf or 'ninguno'}")
        self.actualizarRedActual()
        self.actualizarControles()

    def detenerCaptura(self) -> None:
        if not self.motorCaptura.estaCapturando():
            return
        self.motorCaptura.detener()
        self.procesarCola(vaciarTodo=True)
        self.temporizador.stop()
        self.temporizadorEstadisticas.stop()
        if self.inicioCaptura is not None:
            self.duracionAcumulada += time.monotonic() - self.inicioCaptura
            self.inicioCaptura = None
        self.actualizarEstadisticas(contarSegundo=False)
        self.establecerEstado("detenido", "Detenido")
        self.mostrarMensaje(f"Captura detenida: {self.totalCapturados:,} paquetes.")
        self.actualizarRedActual()
        self.actualizarControles()

    def limpiarCaptura(self) -> None:
        self.motorCaptura.vaciarCola()
        self.modeloTabla.limpiar()
        self.gestorPcap.limpiar()
        self.totalCapturados = 0
        self.totalBytes = 0
        self.paquetesEnSegundo = 0
        self.duracionAcumulada = 0.0
        if self.inicioCaptura is not None:
            self.inicioCaptura = time.monotonic()
        self.tiempoInicial = None
        self.conteoProtocolos = {}
        self.numeroSeleccionado = None
        self.ui.arbolDetalles.clear()
        self.ui.txtPayload.clear()
        self.graficaRitmo.limpiar()
        self.actualizarContador()
        self.actualizarEstadisticas(contarSegundo=False)
        self.actualizarControles()

    def cambiarLimiteMemoria(self, valor: int) -> None:
        self.gestorPcap.establecerLimite(valor)
        self.modeloTabla.establecerLimite(valor)
        self.actualizarMemoria()

    # ------------------------------------------------------------------
    # Ciclo del QTimer: cola -> parser -> tabla
    # ------------------------------------------------------------------

    def procesarCola(self, vaciarTodo: bool = False) -> None:
        inicioCiclo = time.perf_counter()
        filasNuevas = []
        while True:
            lote = self.motorCaptura.extraerLote(tamanoLoteCola)
            if not lote:
                break
            for paquete in lote:
                self.totalCapturados += 1
                self.paquetesEnSegundo += 1
                if self.tiempoInicial is None:
                    self.tiempoInicial = float(paquete.time)
                try:
                    resumen = self.analizador.obtenerResumen(paquete, self.totalCapturados)
                except Exception as error:  # un paquete malformado no detiene la captura
                    resumen = {"numero": self.totalCapturados, "tiempo": "", "macOrigen": "", "macDestino": "",
                               "ipOrigen": "", "ipDestino": "", "protocolo": "Otro", "puertoOrigen": "",
                               "puertoDestino": "", "longitud": len(paquete), "info": f"Error al analizar: {error}"}
                self.totalBytes += int(resumen["longitud"] or 0)
                self.gestorPcap.agregarPaquete(self.totalCapturados, paquete)
                self.conteoProtocolos[resumen["protocolo"]] = self.conteoProtocolos.get(resumen["protocolo"], 0) + 1
                filasNuevas.append(resumen)
            if not vaciarTodo and time.perf_counter() - inicioCiclo > tiempoMaximoPorCicloSeg:
                break

        if filasNuevas:
            self.modeloTabla.agregarFilas(filasNuevas)
            if self.ui.chkAutoDesplazar.isChecked():
                self.ui.tblPaquetes.scrollToBottom()
            self.actualizarContador()
            self.actualizarControles()

        error = self.motorCaptura.revisarError()
        if error:
            self.temporizador.stop()
            self.temporizadorEstadisticas.stop()
            self.establecerEstado("error", "Error")
            self.actualizarRedActual()
            self.actualizarControles()
            QMessageBox.critical(self, "Error de captura", error)

    # ------------------------------------------------------------------
    # Estadísticas (visualización gráfica)
    # ------------------------------------------------------------------

    def actualizarEstadisticas(self, contarSegundo: bool = True) -> None:
        if contarSegundo:
            self.graficaRitmo.agregarValor(self.paquetesEnSegundo)
            self.ui.lblValorRitmo.setText(f"{self.paquetesEnSegundo:,}")
            self.paquetesEnSegundo = 0
        elif not self.motorCaptura.estaCapturando():
            self.ui.lblValorRitmo.setText("0")
        duracion = self.duracionAcumulada
        if self.inicioCaptura is not None:
            duracion += time.monotonic() - self.inicioCaptura
        minutos, segundos = divmod(int(duracion), 60)
        self.ui.lblValorDuracion.setText(f"{minutos:02d}:{segundos:02d}")
        self.ui.lblValorTotal.setText(f"{self.totalCapturados:,}")
        self.ui.lblValorBytes.setText(formatearBytes(self.totalBytes))
        self.graficaProtocolos.establecerDatos([
            (protocolo, self.conteoProtocolos[protocolo], self.coloresProtocolo[protocolo])
            for protocolo in ordenProtocolos if self.conteoProtocolos.get(protocolo)
        ])

    # ------------------------------------------------------------------
    # Paneles de detalle y carga útil
    # ------------------------------------------------------------------

    def alSeleccionarFila(self, actual: QModelIndex, _anterior: QModelIndex) -> None:
        self.numeroSeleccionado = self.modeloTabla.numeroEnFila(actual.row()) if actual.isValid() else None
        self.mostrarDetalles()
        self.refrescarPayload()

    def mostrarDetalles(self) -> None:
        arbol = self.ui.arbolDetalles
        arbol.clear()
        if self.numeroSeleccionado is None:
            return
        paquete = self.gestorPcap.obtenerPaquete(self.numeroSeleccionado)
        if paquete is None:
            QTreeWidgetItem(arbol, ["Paquete no disponible", "Se descartó por el límite de memoria"])
            return

        # Colores y fuente de las secciones: propiedades del árbol en el .ui
        fuenteTitulo = QFont(arbol.property("fuenteSeccion") or "Silkscreen", 10)
        fuenteTitulo.setBold(True)
        colorTitulo = QBrush(QColor(arbol.property("colorSeccion") or "#89235B"))
        fondoTitulo = QBrush(QColor(arbol.property("fondoSeccion") or "#FFEAF4"))
        colorCampo = QBrush(QColor(arbol.property("colorCampo") or "#7A4A66"))
        for seccion in self.analizador.obtenerDetalles(paquete, self.numeroSeleccionado, self.tiempoInicial):
            elementoSeccion = QTreeWidgetItem(arbol, [seccion["titulo"], ""])
            elementoSeccion.setFont(0, fuenteTitulo)
            elementoSeccion.setForeground(0, colorTitulo)
            elementoSeccion.setBackground(0, fondoTitulo)
            elementoSeccion.setBackground(1, fondoTitulo)
            elementoSeccion.setFirstColumnSpanned(True)
            for campo, valor in seccion["campos"]:
                elementoCampo = QTreeWidgetItem(elementoSeccion, [str(campo), str(valor)])
                elementoCampo.setForeground(0, colorCampo)
                elementoCampo.setToolTip(1, str(valor))
            elementoSeccion.setExpanded(True)

    def refrescarPayload(self, *_argumentos) -> None:
        if self.numeroSeleccionado is None:
            self.ui.txtPayload.clear()
            return
        paquete = self.gestorPcap.obtenerPaquete(self.numeroSeleccionado)
        if paquete is None:
            self.ui.txtPayload.setPlainText("(Paquete descartado por el límite de memoria)")
            return
        self.ui.txtPayload.setPlainText(
            self.analizador.formatearPayload(paquete, self.ui.chkTramaCompleta.isChecked())
        )

    # ------------------------------------------------------------------
    # Guardar PCAP (en segundo plano)
    # ------------------------------------------------------------------

    def guardarPcap(self) -> None:
        if self.gestorPcap.contar() == 0:
            QMessageBox.information(self, "Guardar PCAP", "No hay paquetes para guardar.")
            return
        carpetaCapturas = obtenerCarpetaBase() / "captures"
        try:
            carpetaCapturas.mkdir(exist_ok=True)
        except OSError:
            carpetaCapturas = Path.home()
        nombreSugerido = f"captura_{datetime.now():%Y%m%d_%H%M%S}.pcap"
        rutaArchivo, _ = QFileDialog.getSaveFileName(
            self, "Guardar captura como PCAP", str(carpetaCapturas / nombreSugerido),
            "Archivos PCAP (*.pcap)",
        )
        if not rutaArchivo:
            return

        instantanea = self.gestorPcap.obtenerInstantanea()
        self.ui.btnGuardarPcap.setEnabled(False)
        self.mostrarMensaje("Guardando PCAP…", 0)
        self.destellos.iniciarContinuo(self.ui.btnGuardarPcap)
        hilo = HiloTarea(self.gestorPcap.guardarPcap, rutaArchivo, instantanea)
        hilo.terminado.connect(self.alGuardarPcap)
        hilo.fallo.connect(lambda mensaje: self.alGuardarPcap((False, mensaje)))
        self.ejecutarEnSegundoPlano(hilo)

    def alGuardarPcap(self, resultado: tuple) -> None:
        exito, mensaje = resultado
        self.destellos.detenerContinuo(rafagaFinal=exito)
        self.actualizarControles()
        if exito:
            self.mostrarMensaje("PCAP guardado.")
            QMessageBox.information(self, "Guardar PCAP", mensaje + "\n\nPuedes abrirlo directamente en Wireshark.")
        else:
            self.mostrarMensaje("")
            QMessageBox.critical(self, "Guardar PCAP", mensaje)

    # ------------------------------------------------------------------
    # Npcap (Windows): descarga desde el sitio oficial e instalación
    # ------------------------------------------------------------------

    def ofrecerInstalarNpcap(self) -> None:
        if self.motorCaptura.npcapInstaladoEnSistema():
            caja = QMessageBox(self)
            caja.setIcon(QMessageBox.Information)
            caja.setWindowTitle("Npcap")
            caja.setText("Npcap ya está instalado.")
            caja.setInformativeText("Reinicia el analizador para empezar a capturar.")
            botonReiniciar = caja.addButton("Reiniciar", QMessageBox.AcceptRole)
            caja.addButton("Después", QMessageBox.RejectRole)
            caja.exec()
            if caja.clickedButton() is botonReiniciar:
                self.reiniciarAplicacion()
            return

        caja = QMessageBox(self)
        caja.setIcon(QMessageBox.Warning)
        caja.setWindowTitle("Falta un componente")
        caja.setText("Para capturar paquetes en Windows se necesita <b>Npcap</b> "
                     "(el mismo controlador que usa Wireshark).")
        caja.setInformativeText(
            "Se descarga de su sitio oficial (npcap.com) y se abre su instalador: solo pulsa "
            "«I Agree» → «Install» → «Finish» con las opciones por defecto.\n\n"
            "Al terminar, el analizador se reinicia solo."
        )
        botonInstalar = caja.addButton("Instalar Npcap", QMessageBox.AcceptRole)
        botonPagina = caja.addButton("Abrir sitio", QMessageBox.ActionRole)
        caja.addButton("Después", QMessageBox.RejectRole)
        caja.setDefaultButton(botonInstalar)
        caja.exec()
        if caja.clickedButton() is botonInstalar:
            self.descargarNpcap()
        elif caja.clickedButton() is botonPagina:
            from core.sniffer_engine import urlDescargaNpcap
            QDesktopServices.openUrl(QUrl(urlDescargaNpcap))

    def descargarNpcap(self) -> None:
        dialogo = QProgressDialog("Descargando Npcap desde npcap.com…", "", 0, 100, self)
        dialogo.setWindowTitle("Npcap")
        dialogo.setCancelButton(None)
        dialogo.setMinimumDuration(0)
        dialogo.setMinimumWidth(380)
        dialogo.setWindowModality(Qt.WindowModal)
        dialogo.show()
        destellosDialogo = CapaDestellos(dialogo)
        destellosDialogo.iniciarContinuo()

        def descargar(reportar):
            return self.motorCaptura.descargarInstaladorNpcap(lambda porcentaje: reportar(porcentaje))

        def alTerminar(rutaInstalador):
            destellosDialogo.detenerContinuo(rafagaFinal=False)
            dialogo.close()
            try:
                proceso = self.motorCaptura.ejecutarInstaladorNpcap(rutaInstalador)
            except Exception as error:
                QMessageBox.critical(self, "Npcap", f"{error}\n\nEl instalador quedó en:\n{rutaInstalador}")
                return
            self.esperarInstalacionNpcap(proceso)

        def alFallar(mensaje):
            destellosDialogo.detenerContinuo(rafagaFinal=False)
            dialogo.close()
            from core.sniffer_engine import urlDescargaNpcap
            QMessageBox.critical(self, "Npcap",
                                 f"No se pudo descargar Npcap:\n{mensaje}\n\nSe abrirá la página oficial para descargarlo a mano.")
            QDesktopServices.openUrl(QUrl(urlDescargaNpcap))

        hilo = HiloTarea(descargar, conProgreso=True)
        hilo.progreso.connect(lambda porcentaje, _mensaje: dialogo.setValue(porcentaje))
        hilo.terminado.connect(alTerminar)
        hilo.fallo.connect(alFallar)
        self.ejecutarEnSegundoPlano(hilo)

    def esperarInstalacionNpcap(self, proceso) -> None:
        """Mientras el asistente de Npcap está abierto, revisa si ya terminó para reiniciar solo."""
        aviso = QMessageBox(self)
        aviso.setIcon(QMessageBox.Information)
        aviso.setWindowTitle("Instalando Npcap")
        aviso.setText("Sigue el asistente de Npcap con las opciones por defecto.")
        aviso.setInformativeText("Cuando termine, el analizador se reiniciará solo.")
        botonReiniciar = aviso.addButton("Reiniciar ya", QMessageBox.AcceptRole)
        aviso.addButton("Cancelar", QMessageBox.RejectRole)
        aviso.setModal(False)
        aviso.show()
        destellosAviso = CapaDestellos(aviso)
        destellosAviso.iniciarContinuo(intervalo=260)

        revisor = QTimer(self)

        def revisar():
            instaladorCerrado = proceso is None or proceso.poll() is not None
            if self.motorCaptura.npcapInstaladoEnSistema() and instaladorCerrado:
                revisor.stop()
                aviso.close()
                self.reiniciarAplicacion()

        def alResponder(boton):
            revisor.stop()
            destellosAviso.detenerContinuo(rafagaFinal=False)
            if boton is botonReiniciar:
                self.reiniciarAplicacion()

        aviso.buttonClicked.connect(alResponder)
        revisor.timeout.connect(revisar)
        revisor.start(1500)

    def reiniciarAplicacion(self) -> None:
        if getattr(sys, "frozen", False):
            QProcess.startDetached(sys.executable, sys.argv[1:])
        else:
            QProcess.startDetached(sys.executable, [str(Path(__file__).resolve()), *sys.argv[1:]])
        QApplication.quit()

    # ------------------------------------------------------------------
    # Ayuda
    # ------------------------------------------------------------------

    def mostrarDiagnostico(self) -> None:
        filas = "".join(
            f"<tr><td>{'✔' if correcto else '✘'}</td><td><b>{concepto}</b></td><td>{valor}</td></tr>"
            for concepto, valor, correcto in self.motorCaptura.diagnosticar()
        )
        caja = QMessageBox(self)
        caja.setWindowTitle("Diagnóstico")
        caja.setTextFormat(Qt.RichText)
        caja.setText("<b>Comprobación del entorno de captura</b>")
        caja.setInformativeText(f"<table cellspacing='6'>{filas}</table>")
        caja.exec()

    def mostrarGuiaRapida(self) -> None:
        QMessageBox.information(
            self, "Guía rápida",
            "1. «Elegir red»: toca la tarjeta de tu red (la que dice «más activa» suele ser la que usas).\n"
            "2. Elige qué quieres ver (todo, solo DNS, solo HTTPS…) y pulsa «Analizar esta red».\n"
            "3. Los paquetes aparecen en el «Listado de paquetes» mientras navegas.\n"
            "4. Haz clic en un paquete para ver sus capas (panel 3) y su contenido en hexadecimal (panel 4).\n"
            "5. «Detener» termina la captura; «Guardar PCAP» crea un archivo que se abre en Wireshark.\n\n"
            "Las ventanas se mueven desde su barra de título, se agrandan desde la esquina y "
            "tienen botones para minimizar, maximizar y cerrar. Ver → Ordenar ventanas las acomoda de nuevo.",
        )

    def mostrarAcercaDe(self) -> None:
        QMessageBox.about(
            self, "Acerca de",
            f"<b>{nombreAplicacion}</b> · versión {versionAplicacion}<br><br>"
            "Proyecto 3 · Redes de Computadoras · ESCOM-IPN<br>"
            "Python + Scapy + Qt (PySide6)<br><br>"
            "Fuentes pixel: Silkscreen y DotGothic16 (SIL Open Font License).<br>"
            "Captura en Windows mediante Npcap (npcap.com).",
        )

    # ------------------------------------------------------------------
    # Estado visual
    # ------------------------------------------------------------------

    def establecerEstado(self, estado: str, texto: str) -> None:
        etiqueta = self.ui.lblEstado
        etiqueta.setText(texto)
        etiqueta.setProperty("estado", estado)
        repulir(etiqueta)
        if estado == "capturando":
            self.temporizadorCorazon.start()
            self.latirCorazon()
        else:
            self.temporizadorCorazon.stop()
            self.ui.lblIconoEstado.setPixmap(self.pixmapCorazonVacio)

    def latirCorazon(self) -> None:
        self.corazonLleno = not self.corazonLleno
        self.ui.lblIconoEstado.setPixmap(self.pixmapCorazon if self.corazonLleno else self.pixmapCorazonVacio)

    def actualizarControles(self) -> None:
        capturando = self.motorCaptura.estaCapturando()
        hayInterfaz = self.interfazSeleccionada() is not None
        hayPaquetes = self.gestorPcap.contar() > 0
        ui = self.ui
        ui.btnIniciar.setEnabled(not capturando and hayInterfaz)
        ui.actionIniciar.setEnabled(not capturando and hayInterfaz)
        ui.btnDetener.setEnabled(capturando)
        ui.actionDetener.setEnabled(capturando)
        ui.btnGuardarPcap.setEnabled(hayPaquetes)
        ui.actionGuardarPcap.setEnabled(hayPaquetes)
        ui.actionElegirRed.setEnabled(not capturando)
        for control in (ui.cmbInterfaz, ui.btnActualizarInterfaces, ui.btnElegirRed, ui.cmbFiltroPredefinido,
                        ui.txtFiltro, ui.btnValidarFiltro, ui.chkPromiscuo):
            control.setEnabled(not capturando)

    def actualizarContador(self) -> None:
        self.ui.lblContador.setText(f"Paquetes: {self.totalCapturados:,}")
        self.actualizarMemoria()

    def actualizarMemoria(self) -> None:
        texto = f"En memoria: {self.gestorPcap.contar():,} / {self.gestorPcap.obtenerLimite():,}"
        if self.gestorPcap.paquetesDescartados:
            texto += f"  ·  fuera del búfer: {self.gestorPcap.paquetesDescartados:,}"
        if self.motorCaptura.paquetesDescartadosCola:
            texto += f"  ·  perdidos por saturación: {self.motorCaptura.paquetesDescartadosCola:,}"
        self.ui.lblMemoria.setText(texto)

    def closeEvent(self, evento) -> None:
        self.motorCaptura.detener()
        self.temporizador.stop()
        self.temporizadorEstadisticas.stop()
        for hilo in list(self.hilosActivos):
            hilo.wait(3000)
        super().closeEvent(evento)


# ---------------------------------------------------------------------------
# Arranque
# ---------------------------------------------------------------------------

def main() -> int:
    if sys.platform.startswith("win"):
        try:  # ícono propio en la barra de tareas de Windows
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("escom.analizadorsniffer")
        except Exception:
            pass

    aplicacion = QApplication(sys.argv)
    aplicacion.setApplicationName(nombreAplicacion)
    aplicacion.setStyle("Fusion")
    aplicacion.setWindowIcon(QIcon(":/iconos/computadora.png"))
    traductor = QTranslator(aplicacion)  # botones estándar en español (Sí/No/Cancelar)
    if traductor.load(QLocale(QLocale.Spanish), "qtbase", "_", QLibraryInfo.path(QLibraryInfo.TranslationsPath)):
        aplicacion.installTranslator(traductor)
    for archivoFuente in ("DotGothic16.ttf", "Silkscreen.ttf", "Silkscreen-Bold.ttf"):
        QFontDatabase.addApplicationFont(f":/fuentes/{archivoFuente}")

    pantallaCarga = PantallaCarga()
    pantallaCarga.centrar()
    pantallaCarga.show()
    pantallaCarga.destellos.iniciarContinuo(pantallaCarga.ui.lblComputadoraCarga, intervalo=130)

    referencias = {}
    inicio = time.monotonic()

    def abrirVentana(datosCarga: dict) -> None:
        ventana = VentanaPrincipal(datosCarga)
        referencias["ventana"] = ventana
        disponible = QApplication.primaryScreen().availableGeometry()
        if disponible.width() < 1440 or disponible.height() < 920:
            ventana.showMaximized()
        else:
            ventana.resize(1400, 900)
            ventana.move(disponible.center() - ventana.rect().center())
            ventana.show()
        pantallaCarga.destellos.detenerContinuo(rafagaFinal=False)
        pantallaCarga.close()

    def alTerminarCarga(datosCarga: dict) -> None:
        restante = max(0.0, duracionMinimaCargaSeg - (time.monotonic() - inicio))
        QTimer.singleShot(int(restante * 1000), lambda: abrirVentana(datosCarga))

    def alFallarCarga(mensaje: str) -> None:
        pantallaCarga.close()
        QMessageBox.critical(None, "No se pudo iniciar", mensaje)
        aplicacion.exit(1)

    hiloCarga = HiloTarea(cargarAplicacion, conProgreso=True)
    hiloCarga.progreso.connect(pantallaCarga.mostrarProgreso)
    hiloCarga.terminado.connect(alTerminarCarga)
    hiloCarga.fallo.connect(alFallarCarga)
    referencias["hiloCarga"] = hiloCarga
    hiloCarga.start()

    return aplicacion.exec()


if __name__ == "__main__":
    sys.exit(main())
