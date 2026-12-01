"""
destellos.py
------------
Efecto visual de destellos pixel art (solo presentación).

CapaDestellos es una capa transparente que se coloca sobre una ventana y dibuja
destellos animados de 4 puntas alrededor de un control. No captura clics, así
que la interfaz sigue funcionando normalmente debajo de ella.

    capa = CapaDestellos(ventana)
    capa.lanzar(ventana.ui.btnIniciar)          # ráfaga corta
    capa.iniciarContinuo(ventana.ui.cmbInterfaz) # mientras algo carga
    capa.detenerContinuo()
"""

import random
import time

from PySide6.QtCore import QEvent, QPoint, QRect, Qt, QTimer
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import QWidget

# Secuencia de cuadros: crece, brilla y se encoge (efecto "twinkle")
secuenciaCuadros = [0, 1, 2, 3, 3, 2, 1, 0]
variantesColor = ("lila", "rosa")


class CapaDestellos(QWidget):

    def __init__(self, padre: QWidget):
        super().__init__(padre)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WA_NoSystemBackground)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setFocusPolicy(Qt.NoFocus)

        self._cuadros = {
            variante: [QPixmap(f":/destellos/destello_{variante}_{indice}.png") for indice in range(4)]
            for variante in variantesColor
        }
        self._destellos = []
        self._animacion = QTimer(self)
        self._animacion.setInterval(40)
        self._animacion.timeout.connect(self._avanzar)

        self._generadorContinuo = QTimer(self)
        self._generadorContinuo.timeout.connect(self._generarContinuo)
        self._objetivoContinuo = None

        padre.installEventFilter(self)
        self.setGeometry(padre.rect())
        self.raise_()

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def lanzar(self, objetivo: QWidget | None = None, cantidad: int = 7,
               duracion: int = 850, margen: int = 14) -> None:
        """Ráfaga de destellos alrededor de 'objetivo' (o de toda la ventana)."""
        area = self._areaDe(objetivo).adjusted(-margen, -margen, margen, margen)
        ahora = time.monotonic()
        for _ in range(cantidad):
            self._destellos.append({
                "x": random.randint(area.left(), max(area.left(), area.right())),
                "y": random.randint(area.top(), max(area.top(), area.bottom())),
                "inicio": ahora + random.uniform(0, 0.35),
                "duracion": duracion / 1000 * random.uniform(0.8, 1.2),
                "variante": random.choice(variantesColor),
            })
        self.raise_()
        if not self._animacion.isActive():
            self._animacion.start()

    def iniciarContinuo(self, objetivo: QWidget | None = None, intervalo: int = 160) -> None:
        """Genera destellos sin parar alrededor de 'objetivo' hasta detenerContinuo()."""
        self._objetivoContinuo = objetivo
        self._generadorContinuo.start(intervalo)
        self._generarContinuo()

    def detenerContinuo(self, rafagaFinal: bool = True) -> None:
        objetivo = self._objetivoContinuo
        self._generadorContinuo.stop()
        self._objetivoContinuo = None
        if rafagaFinal:
            self.lanzar(objetivo, cantidad=9)

    # ------------------------------------------------------------------
    # Funcionamiento interno
    # ------------------------------------------------------------------

    def _areaDe(self, objetivo: QWidget | None) -> QRect:
        padre = self.parentWidget()
        if objetivo is None or objetivo is padre:
            return self.rect()
        esquina = objetivo.mapTo(padre, QPoint(0, 0))
        return QRect(esquina, objetivo.size())

    def _generarContinuo(self) -> None:
        self.lanzar(self._objetivoContinuo, cantidad=2, duracion=900, margen=18)

    def _avanzar(self) -> None:
        ahora = time.monotonic()
        self._destellos = [d for d in self._destellos if ahora - d["inicio"] < d["duracion"]]
        if not self._destellos and not self._generadorContinuo.isActive():
            self._animacion.stop()
        self.update()

    def eventFilter(self, objeto, evento) -> bool:
        try:
            if objeto is self.parentWidget() and evento.type() == QEvent.Resize:
                self.setGeometry(objeto.rect())
                self.raise_()
        except RuntimeError:
            pass  # Qt ya destruyó el widget (ocurre al cerrar la aplicación)
        return False

    def paintEvent(self, _evento) -> None:
        if not self._destellos:
            return
        pintor = QPainter(self)
        pintor.setRenderHint(QPainter.SmoothPixmapTransform, False)  # píxeles nítidos
        ahora = time.monotonic()
        for destello in self._destellos:
            progreso = (ahora - destello["inicio"]) / destello["duracion"]
            if progreso < 0 or progreso >= 1:
                continue
            indice = secuenciaCuadros[min(int(progreso * len(secuenciaCuadros)), len(secuenciaCuadros) - 1)]
            cuadro = self._cuadros[destello["variante"]][indice]
            pintor.setOpacity(1.0 if progreso < 0.75 else (1 - progreso) / 0.25)
            pintor.drawPixmap(destello["x"] - cuadro.width() // 2, destello["y"] - cuadro.height() // 2, cuadro)
        pintor.end()
