"""
graficas.py
-----------
Gráficas pixel art de la interfaz.

Solo dibujan formas: los colores y la fuente se definen en la hoja de estilos
del .ui mediante qproperty (por ejemplo `GraficaActividad { qproperty-colorBarra: #F10291; }`),
así que el aspecto se edita desde Qt Creator.
"""

from collections import deque

from PySide6.QtCore import Property, QRect, QSize, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QSizePolicy, QWidget

tamanoPixel = 3  # las alturas se redondean a múltiplos de este valor (aspecto pixelado)


def _propiedadColor(nombreAtributo: str, valorInicial: str):
    """Crea una Property(QColor) que se puede asignar desde la hoja de estilos."""

    def leer(self):
        return getattr(self, nombreAtributo, QColor(valorInicial))

    def escribir(self, color):
        setattr(self, nombreAtributo, QColor(color))
        self.update()

    return Property(QColor, leer, escribir)


class GraficaActividad(QWidget):
    """Barras verticales con las últimas N muestras (paquetes por segundo)."""

    colorBarra = _propiedadColor("_colorBarra", "#F10291")
    colorBarraSuave = _propiedadColor("_colorBarraSuave", "#FFB8DA")
    colorFondo = _propiedadColor("_colorFondo", "#FFF8FB")
    colorGuia = _propiedadColor("_colorGuia", "#F6D9E7")

    def __init__(self, muestras: int = 30, padre=None):
        super().__init__(padre)
        self._valores = deque([0.0] * muestras, maxlen=muestras)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setMinimumHeight(24)

    def sizeHint(self) -> QSize:
        return QSize(130, 34)

    def agregarValor(self, valor: float) -> None:
        self._valores.append(max(0.0, float(valor)))
        self.update()

    def limpiar(self) -> None:
        for indice in range(len(self._valores)):
            self._valores[indice] = 0.0
        self.update()

    def promedioReciente(self, cuantos: int = 5) -> float:
        recientes = list(self._valores)[-cuantos:]
        return sum(recientes) / max(1, len(recientes))

    def paintEvent(self, _evento) -> None:
        pintor = QPainter(self)
        ancho, alto = self.width(), self.height()
        pintor.fillRect(self.rect(), self.colorFondo)
        pintor.fillRect(QRect(0, alto - 2, ancho, 2), self.colorGuia)

        cantidad = len(self._valores)
        separacion = 2
        anchoBarra = max(2, (ancho - separacion * (cantidad - 1)) // cantidad)
        maximo = max(max(self._valores), 1.0)
        altoUtil = alto - 4
        x = ancho - cantidad * (anchoBarra + separacion) + separacion
        for posicion, valor in enumerate(self._valores):
            if valor > 0:
                altura = max(tamanoPixel, round(valor / maximo * altoUtil / tamanoPixel) * tamanoPixel)
                color = self.colorBarra if posicion >= cantidad - 3 else self.colorBarraSuave
                pintor.fillRect(QRect(x, alto - 2 - altura, anchoBarra, altura), color)
            x += anchoBarra + separacion
        pintor.end()


class GraficaProtocolos(QWidget):
    """Barras horizontales: paquetes por protocolo con cantidad y porcentaje."""

    colorTexto = _propiedadColor("_colorTexto", "#3A0F24")
    colorPista = _propiedadColor("_colorPista", "#FFF0F7")
    colorBorde = _propiedadColor("_colorBorde", "#89235B")

    altoFila = 18
    separacionFilas = 5
    anchoNombre = 64

    def __init__(self, padre=None):
        super().__init__(padre)
        self._datos = []  # [(nombre, cantidad, QColor)]
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

    def establecerDatos(self, datos: list) -> None:
        self._datos = [(nombre, cantidad, QColor(color)) for nombre, cantidad, color in datos]
        self.setMinimumHeight(max(30, len(self._datos) * (self.altoFila + self.separacionFilas)))
        self.updateGeometry()
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(260, max(1, len(self._datos)) * (self.altoFila + self.separacionFilas))

    def paintEvent(self, _evento) -> None:
        pintor = QPainter(self)
        pintor.setFont(self.font())
        metricas = pintor.fontMetrics()
        total = sum(cantidad for _, cantidad, _ in self._datos) or 1
        maximo = max([cantidad for _, cantidad, _ in self._datos] + [1])
        anchoTexto = metricas.horizontalAdvance("00000 (100%)") + 8
        inicioPista = self.anchoNombre
        anchoPista = max(10, self.width() - inicioPista - anchoTexto)

        if not self._datos:
            pintor.setPen(self.colorTexto)
            pintor.drawText(self.rect(), Qt.AlignCenter, "Aún no hay paquetes")
            pintor.end()
            return
        y = 0
        for nombre, cantidad, color in self._datos:
            pintor.setPen(self.colorTexto)
            pintor.drawText(QRect(0, y, self.anchoNombre - 6, self.altoFila), Qt.AlignVCenter | Qt.AlignLeft, nombre)
            pintor.fillRect(QRect(inicioPista, y + 2, anchoPista, self.altoFila - 4), self.colorPista)
            if cantidad:
                anchoBarra = max(4, int(cantidad / maximo * anchoPista) // 4 * 4)
                pintor.fillRect(QRect(inicioPista, y + 2, anchoBarra, self.altoFila - 4), color)
                pintor.fillRect(QRect(inicioPista, y + self.altoFila - 4, anchoBarra, 2), color.darker(135))
            porcentaje = cantidad * 100 / total if cantidad else 0
            pintor.setPen(self.colorTexto)
            pintor.drawText(QRect(inicioPista + anchoPista + 8, y, anchoTexto, self.altoFila),
                            Qt.AlignVCenter | Qt.AlignLeft, f"{cantidad:,} ({porcentaje:.0f}%)")
            y += self.altoFila + self.separacionFilas
        pintor.end()
