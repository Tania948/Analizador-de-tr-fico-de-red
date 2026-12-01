"""
selector_red.py
---------------
Pantalla "¿Qué red quieres analizar?".

Muestra una tarjeta por interfaz con su tráfico en vivo (contadores del sistema
operativo, sin capturar). Al tocar una tarjeta se llena el panel de información;
con doble clic o "Analizar esta red" se elige la red y se inicia la captura.

El diseño está en ui/selector_red.ui y ui/tarjeta_red.ui; aquí solo hay comportamiento.
"""

import time
from collections import deque

from PySide6.QtCore import QEvent, Qt, QTimer, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QDialog, QFrame

from ui.ui_selector_red import Ui_SelectorRed
from ui.ui_tarjeta_red import Ui_TarjetaRed
from vistas.destellos import CapaDestellos
from vistas.escritorio import repulir
from vistas.graficas import GraficaActividad

intervaloMuestreoMs = 700


def formatearBytes(cantidad: float) -> str:
    for unidad in ("B", "KB", "MB", "GB", "TB"):
        if cantidad < 1024 or unidad == "TB":
            return f"{cantidad:,.0f} {unidad}" if unidad == "B" else f"{cantidad:,.1f} {unidad}"
        cantidad /= 1024
    return f"{cantidad:,.1f} TB"


class TarjetaRed(QFrame):
    """Una tarjeta del selector (diseño: ui/tarjeta_red.ui)."""

    elegida = Signal(int)
    confirmada = Signal(int)

    def __init__(self, indice: int, datos: dict, tipo: str, padre=None):
        super().__init__(padre)
        self.ui = Ui_TarjetaRed()
        self.ui.setupUi(self)
        self.indice = indice
        self.grafica = GraficaActividad(muestras=24)
        self.ui.contenedorGraficaTarjeta.layout().addWidget(self.grafica)
        self.ui.lblIconoTipo.setPixmap(QPixmap(f":/iconos/red_{tipo}@2x.png"))
        self.ui.lblNombreRed.setText(datos["nombre"] if datos["descripcion"] == datos["nombre"] else
                                     self._nombreCorto(datos))
        self.ui.lblDetalleRed.setText(f"{datos['ip'] or 'sin IP'}  ·  {datos['mac'] or 'sin MAC'}")
        self.setToolTip(datos["etiqueta"])
        self.ui.lblInsignia.hide()

    @staticmethod
    def _nombreCorto(datos: dict) -> str:
        # En Windows el nombre amigable ("Wi-Fi", "Ethernet") es más claro que la descripción del adaptador
        return datos["nombre"] if len(datos["nombre"]) < 40 else datos["descripcion"]

    def marcarSeleccionada(self, seleccionada: bool) -> None:
        self.setProperty("seleccionada", "true" if seleccionada else "false")
        repulir(self)

    def mostrarActividad(self, paquetesPorSegundo: float, esMasActiva: bool) -> None:
        self.grafica.agregarValor(paquetesPorSegundo)
        self.ui.lblRitmo.setText(f"{paquetesPorSegundo:,.0f} paq/s")
        self.ui.lblInsignia.setVisible(esMasActiva)

    def mousePressEvent(self, evento) -> None:
        if evento.button() == Qt.LeftButton:
            self.elegida.emit(self.indice)
        super().mousePressEvent(evento)

    def mouseDoubleClickEvent(self, evento) -> None:
        if evento.button() == Qt.LeftButton:
            self.confirmada.emit(self.indice)


class DialogoSelectorRed(QDialog):
    """Devuelve (indiceInterfaz, filtroBpf, iniciarCaptura) en self.resultado."""

    def __init__(self, motorCaptura, interfaces: list, filtros: list, indiceActual: int = 0, padre=None):
        super().__init__(padre, Qt.Dialog | Qt.FramelessWindowHint)
        self.ui = Ui_SelectorRed()
        self.ui.setupUi(self)
        self.motorCaptura = motorCaptura
        self.interfaces = interfaces
        self.resultado = None
        self.indiceSeleccionado = None
        self.tarjetas = []
        self._arrastre = None
        self._muestraAnterior = None
        self._historial = {}

        self.destellos = CapaDestellos(self)
        self.graficaInfo = GraficaActividad(muestras=40)
        self.ui.contenedorGraficaInfo.layout().addWidget(self.graficaInfo)

        for texto, expresion in filtros:
            self.ui.cmbFiltroInicial.addItem(texto, expresion)

        self._crearTarjetas()
        self.ui.btnAnalizar.clicked.connect(lambda: self._aceptar(iniciar=True))
        self.ui.btnSoloAbrir.clicked.connect(lambda: self._aceptar(iniciar=False))
        self.ui.btnCerrarSelector.clicked.connect(self.reject)
        self.ui.barraSelector.installEventFilter(self)

        self.temporizador = QTimer(self)
        self.temporizador.setInterval(intervaloMuestreoMs)
        self.temporizador.timeout.connect(self._muestrear)
        self.temporizador.start()
        self._muestrear()

        if self.tarjetas:
            self._seleccionar(min(max(indiceActual, 0), len(self.tarjetas) - 1), conDestellos=False)
        else:
            self.ui.lblInfoNombre.setText("No hay redes")
            self.ui.lblInfoDescripcion.setText("No se detectaron interfaces de red. Revisa que Npcap esté instalado.")
            self.ui.btnAnalizar.setEnabled(False)
            self.ui.btnSoloAbrir.setEnabled(False)

    # ------------------------------------------------------------------

    def _crearTarjetas(self) -> None:
        layoutTarjetas = self.ui.layoutTarjetas
        for indice, datos in enumerate(self.interfaces):
            tipo = self.motorCaptura.clasificarInterfaz(datos)
            tarjeta = TarjetaRed(indice, datos, tipo, self.ui.contenedorTarjetas)
            tarjeta.elegida.connect(self._seleccionar)
            tarjeta.confirmada.connect(self._confirmar)
            layoutTarjetas.insertWidget(layoutTarjetas.count() - 1, tarjeta)
            self.tarjetas.append(tarjeta)
            self._historial[indice] = deque(maxlen=6)

    def _seleccionar(self, indice: int, conDestellos: bool = True) -> None:
        self.indiceSeleccionado = indice
        for tarjeta in self.tarjetas:
            tarjeta.marcarSeleccionada(tarjeta.indice == indice)
        datos = self.interfaces[indice]
        tipo = self.motorCaptura.clasificarInterfaz(datos)
        from core.sniffer_engine import descripcionesTipo
        self.ui.lblInfoIcono.setPixmap(QPixmap(f":/iconos/red_{tipo}@2x.png"))
        self.ui.lblInfoNombre.setText(datos["nombre"])
        self.ui.lblInfoDescripcion.setText(datos["descripcion"] if datos["descripcion"] != datos["nombre"] else "")
        self.ui.lblInfoTipo.setText(descripcionesTipo.get(tipo, tipo))
        self.ui.lblInfoIp.setText(datos["ip"] or "sin dirección IPv4")
        self.ui.lblInfoMac.setText(datos["mac"] or "—")
        self.graficaInfo.limpiar()
        for valor in self._historial.get(indice, []):
            self.graficaInfo.agregarValor(valor)
        self._actualizarTotales()
        if conDestellos:
            self.destellos.lanzar(self.tarjetas[indice], cantidad=5)

    def _confirmar(self, indice: int) -> None:
        self._seleccionar(indice, conDestellos=False)
        self._aceptar(iniciar=True)

    def _aceptar(self, iniciar: bool) -> None:
        if self.indiceSeleccionado is None:
            return
        self.resultado = (self.indiceSeleccionado, self.ui.cmbFiltroInicial.currentData() or "", iniciar)
        self.temporizador.stop()
        self.accept()

    # ------------------------------------------------------------------
    # Tráfico en vivo
    # ------------------------------------------------------------------

    def _muestrear(self) -> None:
        ahora = time.monotonic()
        contadores = self.motorCaptura.leerContadoresInterfaces()
        ritmos = {}
        if self._muestraAnterior is not None:
            tiempoAnterior, contadoresAnteriores = self._muestraAnterior
            intervalo = max(0.001, ahora - tiempoAnterior)
            for indice, datos in enumerate(self.interfaces):
                actual = self.motorCaptura.contadoresDe(datos, contadores)
                anterior = self.motorCaptura.contadoresDe(datos, contadoresAnteriores)
                if actual and anterior:
                    ritmos[indice] = max(0, actual["paquetes"] - anterior["paquetes"]) / intervalo
                else:
                    ritmos[indice] = 0.0
                self._historial[indice].append(ritmos[indice])
        self._muestraAnterior = (ahora, contadores)
        self._contadoresActuales = contadores
        if not ritmos:
            return

        promedios = {i: sum(h) / max(1, len(h)) for i, h in self._historial.items()}
        masActiva = max(promedios, key=promedios.get) if promedios and max(promedios.values()) > 0.5 else None
        for tarjeta in self.tarjetas:
            tarjeta.mostrarActividad(ritmos.get(tarjeta.indice, 0.0), tarjeta.indice == masActiva)
        if self.indiceSeleccionado is not None:
            self.graficaInfo.agregarValor(ritmos.get(self.indiceSeleccionado, 0.0))
            self._actualizarTotales(ritmos.get(self.indiceSeleccionado))

    def _actualizarTotales(self, ritmo: float | None = None) -> None:
        if self.indiceSeleccionado is None:
            return
        contadores = getattr(self, "_contadoresActuales", {}) or {}
        actual = self.motorCaptura.contadoresDe(self.interfaces[self.indiceSeleccionado], contadores)
        if actual:
            self.ui.lblInfoRecibido.setText(formatearBytes(actual["bytesRecibidos"]))
            self.ui.lblInfoEnviado.setText(formatearBytes(actual["bytesEnviados"]))
        else:
            self.ui.lblInfoRecibido.setText("—")
            self.ui.lblInfoEnviado.setText("—")
        if ritmo is not None:
            self.ui.lblInfoRitmo.setText(f"{ritmo:,.0f} paquetes/s" if ritmo >= 1 else "en calma")

    # ------------------------------------------------------------------
    # Ventana sin marco: se arrastra desde su barra de título
    # ------------------------------------------------------------------

    def eventFilter(self, objeto, evento) -> bool:
        if objeto is self.ui.barraSelector:
            if evento.type() == QEvent.MouseButtonPress and evento.button() == Qt.LeftButton:
                self._arrastre = evento.globalPosition().toPoint() - self.frameGeometry().topLeft()
                return True
            if evento.type() == QEvent.MouseMove and self._arrastre is not None:
                self.move(evento.globalPosition().toPoint() - self._arrastre)
                return True
            if evento.type() == QEvent.MouseButtonRelease:
                self._arrastre = None
        return super().eventFilter(objeto, evento)

    def showEvent(self, evento) -> None:
        super().showEvent(evento)
        QTimer.singleShot(150, lambda: self.destellos.lanzar(self.ui.lblPregunta, cantidad=6))

    def closeEvent(self, evento) -> None:
        self.temporizador.stop()
        super().closeEvent(evento)

