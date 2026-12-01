"""
escritorio.py
-------------
Convierte los paneles diseñados en Qt Creator (ui/mainwindow.ui, página por
página de 'pilaPaneles') en ventanas dentro de la aplicación:

  * Arrastrar desde la barra de título, redimensionar desde la esquina.
  * Botón minimizar  -> la ventana se oculta y queda su pestaña en la barra de tareas.
  * Botón maximizar  -> ocupa todo el escritorio; otra vez -> regresa a su tamaño.
  * Botón cerrar     -> se oculta por completo; se vuelve a abrir desde Ver / Paneles.
  * Doble clic en la barra de título = maximizar / restaurar.
  * Clic en la pestaña de la barra de tareas: restaura, activa o minimiza (como en Windows).
  * "Ordenar ventanas" acomoda todo en la distribución inicial y, mientras el
    usuario no mueva nada a mano, se reacomoda solo al cambiar el tamaño.

Aquí solo hay comportamiento: el aspecto de las ventanas, botones y pestañas
está en la hoja de estilos del .ui (propiedades 'clase', 'activa', etc.).
"""

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, Qt, QTimer
from PySide6.QtGui import QAction, QBrush, QIcon, QPixmap
from PySide6.QtWidgets import QMdiArea, QMdiSubWindow, QSizeGrip, QToolButton, QWidget

abierto, minimizado, cerrado = "abierto", "minimizado", "cerrado"


def repulir(widget) -> None:
    """Vuelve a aplicar la hoja de estilos después de cambiar una propiedad dinámica."""
    widget.style().unpolish(widget)
    widget.style().polish(widget)
    widget.update()


class PanelEscritorio:
    """Datos de una ventana del escritorio."""

    def __init__(self, clave, titulo, panel, barra, botonMinimizar, botonMaximizar, botonCerrar,
                 rutaIcono, fila, peso):
        self.clave = clave
        self.titulo = titulo
        self.panel = panel
        self.barra = barra
        self.botonMinimizar = botonMinimizar
        self.botonMaximizar = botonMaximizar
        self.botonCerrar = botonCerrar
        self.rutaIcono = rutaIcono
        self.fila = fila          # "superior", "media" o "inferior" en la distribución automática
        self.peso = peso          # proporción del ancho dentro de su fila
        self.estado = abierto
        self.estabaMaximizada = False
        self.subventana = None
        self.agarradera = None
        self.pestana = None
        self.accionVer = None


class EscritorioRetro(QObject):

    margen = 8
    separacion = 10

    def __init__(self, area: QMdiArea, contenedorPestanas, menuVer, padre=None):
        super().__init__(padre)
        self.area = area
        self.contenedorPestanas = contenedorPestanas
        self.menuVer = menuVer
        self.paneles = {}
        self.orden = []
        self.distribucionAutomatica = True
        self._arrastre = None

        rutaFondo = area.property("imagenFondo")
        if rutaFondo:
            area.setBackground(QBrush(QPixmap(rutaFondo)))
        area.setOption(QMdiArea.DontMaximizeSubWindowOnActivation, True)
        area.subWindowActivated.connect(self._alActivarSubventana)
        area.viewport().installEventFilter(self)

    # ------------------------------------------------------------------
    # Registro de paneles
    # ------------------------------------------------------------------

    def agregarPanel(self, clave, titulo, panel, barra, botonMinimizar=None, botonMaximizar=None,
                     botonCerrar=None, rutaIcono=None, fila="inferior", peso=1, anchoMinimo=260,
                     altoMinimo=140) -> PanelEscritorio:
        datos = PanelEscritorio(clave, titulo, panel, barra, botonMinimizar, botonMaximizar, botonCerrar,
                                rutaIcono, fila, peso)
        subventana = self.area.addSubWindow(panel, Qt.SubWindow | Qt.FramelessWindowHint)
        subventana.setAttribute(Qt.WA_DeleteOnClose, False)
        subventana.setMinimumSize(anchoMinimo, altoMinimo)
        subventana.installEventFilter(self)
        datos.subventana = subventana

        datos.agarradera = QSizeGrip(subventana)
        datos.agarradera.setToolTip("Arrastra para cambiar el tamaño")
        datos.agarradera.installEventFilter(self)

        barra.installEventFilter(self)
        if botonMinimizar:
            botonMinimizar.clicked.connect(lambda: self.minimizar(clave))
        if botonMaximizar:
            botonMaximizar.clicked.connect(lambda: self.alternarMaximizar(clave))
            botonMaximizar.setProperty("iconoNormal", ":/iconos/boton_maximizar.png")
        if botonCerrar:
            botonCerrar.clicked.connect(lambda: self.cerrar(clave))

        datos.pestana = self._crearPestana(datos)
        datos.accionVer = QAction(titulo, self.menuVer)
        datos.accionVer.setCheckable(True)
        datos.accionVer.setChecked(True)
        if rutaIcono:
            datos.accionVer.setIcon(QIcon(rutaIcono))
        datos.accionVer.toggled.connect(lambda marcado, c=clave: self.abrir(c) if marcado else self.cerrar(c))
        self.menuVer.addAction(datos.accionVer)

        self.paneles[clave] = datos
        self.orden.append(clave)
        subventana.show()
        return datos

    def _crearPestana(self, datos: PanelEscritorio) -> QToolButton:
        pestana = QToolButton(self.contenedorPestanas)
        pestana.setText(datos.panel.property("nombreCorto") or datos.titulo.split(". ", 1)[-1])
        pestana.setToolTip(datos.titulo)
        pestana.setProperty("clase", "chip")
        pestana.setCheckable(True)
        pestana.setChecked(True)
        pestana.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        pestana.setCursor(Qt.PointingHandCursor)
        if datos.rutaIcono:
            pestana.setIcon(QIcon(datos.rutaIcono))
        pestana.clicked.connect(lambda _marcado=False, c=datos.clave: self._alPulsarPestana(c))
        self.contenedorPestanas.layout().addWidget(pestana)
        return pestana

    # ------------------------------------------------------------------
    # Acciones de ventana
    # ------------------------------------------------------------------

    def minimizar(self, clave: str) -> None:
        datos = self.paneles[clave]
        datos.estabaMaximizada = datos.subventana.isMaximized()
        datos.subventana.hide()
        datos.estado = minimizado
        self._sincronizar(datos)

    def restaurar(self, clave: str) -> None:
        datos = self.paneles[clave]
        datos.estado = abierto
        if datos.estabaMaximizada:
            datos.subventana.showMaximized()
        else:
            datos.subventana.show()
        self.area.setActiveSubWindow(datos.subventana)
        self._sincronizar(datos)

    def cerrar(self, clave: str) -> None:
        datos = self.paneles[clave]
        if datos.estado == cerrado:
            return
        if datos.subventana.isMaximized():
            datos.subventana.showNormal()
        datos.subventana.hide()
        datos.estado = cerrado
        self._sincronizar(datos)

    def abrir(self, clave: str) -> None:
        datos = self.paneles[clave]
        if datos.estado == abierto:
            self.area.setActiveSubWindow(datos.subventana)
            return
        self.restaurar(clave)

    def alternarMaximizar(self, clave: str) -> None:
        datos = self.paneles[clave]
        if datos.subventana.isMaximized():
            datos.subventana.showNormal()
            if self.distribucionAutomatica:
                self.ordenar()
        else:
            datos.subventana.showMaximized()
        self.area.setActiveSubWindow(datos.subventana)
        self._actualizarBotonMaximizar(datos)

    def _alPulsarPestana(self, clave: str) -> None:
        datos = self.paneles[clave]
        if datos.estado != abierto:
            self.restaurar(clave)
        elif self.area.activeSubWindow() is datos.subventana:
            self.minimizar(clave)
        else:
            self.area.setActiveSubWindow(datos.subventana)
            self._sincronizar(datos)

    def _sincronizar(self, datos: PanelEscritorio) -> None:
        datos.pestana.setVisible(datos.estado != cerrado)
        datos.pestana.setChecked(datos.estado == abierto)
        datos.accionVer.blockSignals(True)
        datos.accionVer.setChecked(datos.estado != cerrado)
        datos.accionVer.blockSignals(False)
        self._actualizarBotonMaximizar(datos)
        if self.distribucionAutomatica:
            QTimer.singleShot(0, self.ordenar)

    def _actualizarBotonMaximizar(self, datos: PanelEscritorio) -> None:
        boton = datos.botonMaximizar
        if boton is None:
            return
        maximizada = datos.subventana.isMaximized()
        ruta = boton.property("iconoAlterno") if maximizada else boton.property("iconoNormal")
        if ruta:
            boton.setIcon(QIcon(ruta))
        boton.setToolTip("Restaurar tamaño" if maximizada else "Maximizar")
        datos.agarradera.setVisible(not maximizada)

    def _alActivarSubventana(self, subventanaActiva) -> None:
        for datos in self.paneles.values():
            activa = "true" if datos.subventana is subventanaActiva else "false"
            if datos.panel.property("activa") != activa:
                datos.panel.setProperty("activa", activa)
                datos.barra.setProperty("activa", activa)
                repulir(datos.panel)
                repulir(datos.barra)
                for hijo in datos.barra.findChildren(QWidget):
                    repulir(hijo)

    # ------------------------------------------------------------------
    # Distribución automática
    # ------------------------------------------------------------------

    def ordenar(self, forzar: bool = False) -> None:
        """Acomoda las ventanas abiertas: superior (configuración), media (tabla) e inferior.

        Las llamadas automáticas respetan una ventana maximizada; "Ordenar ventanas"
        (forzar=True) la restaura y acomoda todo.
        """
        area = self.area.viewport().rect()
        if area.width() < 50 or area.height() < 50:
            return
        visibles = [self.paneles[c] for c in self.orden if self.paneles[c].estado == abierto]
        if not forzar and any(d.subventana.isMaximized() for d in visibles):
            return
        self.distribucionAutomatica = True
        for datos in visibles:
            if datos.subventana.isMaximized():
                datos.subventana.showNormal()
                self._actualizarBotonMaximizar(datos)

        filas = {nombre: [d for d in visibles if d.fila == nombre] for nombre in ("superior", "media", "inferior")}
        presentes = [nombre for nombre in ("superior", "media", "inferior") if filas[nombre]]
        if not presentes:
            return

        altoDisponible = area.height() - 2 * self.margen - self.separacion * (len(presentes) - 1)
        alturas = {}
        if "superior" in presentes:
            alturas["superior"] = max(d.subventana.minimumHeight() for d in filas["superior"])
            alturas["superior"] = max(alturas["superior"],
                                      max(d.panel.sizeHint().height() for d in filas["superior"]))
            altoDisponible -= alturas["superior"]
        restantes = [nombre for nombre in ("media", "inferior") if nombre in presentes]
        if len(restantes) == 2:
            alturas["media"] = int(altoDisponible * 0.54)
            alturas["inferior"] = altoDisponible - alturas["media"]
        elif restantes:
            alturas[restantes[0]] = altoDisponible

        y = self.margen
        for nombre in presentes:
            elementos = filas[nombre]
            anchoDisponible = area.width() - 2 * self.margen - self.separacion * (len(elementos) - 1)
            pesoTotal = sum(d.peso for d in elementos)
            x = self.margen
            for posicion, datos in enumerate(elementos):
                if posicion == len(elementos) - 1:
                    ancho = area.width() - self.margen - x
                else:
                    ancho = int(anchoDisponible * datos.peso / pesoTotal)
                datos.subventana.setGeometry(QRect(x, y, ancho, alturas[nombre]))
                x += ancho + self.separacion
            y += alturas[nombre] + self.separacion
        self.distribucionAutomatica = True

    # ------------------------------------------------------------------
    # Eventos: arrastrar, redimensionar y reacomodo automático
    # ------------------------------------------------------------------

    def _panelDeBarra(self, objeto):
        for datos in self.paneles.values():
            if datos.barra is objeto:
                return datos
        return None

    def eventFilter(self, objeto, evento) -> bool:
        try:
            return self._filtrarEvento(objeto, evento)
        except RuntimeError:
            # Qt ya destruyó el widget (ocurre al cerrar la aplicación)
            return False

    def _filtrarEvento(self, objeto, evento) -> bool:
        tipo = evento.type()

        if objeto is self.area.viewport() and tipo == QEvent.Resize:
            if self.distribucionAutomatica:
                QTimer.singleShot(0, self.ordenar)
            return False

        if isinstance(objeto, QMdiSubWindow) and tipo == QEvent.Resize:
            for datos in self.paneles.values():
                if datos.subventana is objeto:
                    tamanoAgarradera = datos.agarradera.sizeHint()
                    datos.agarradera.move(objeto.width() - tamanoAgarradera.width() - 7,
                                          objeto.height() - tamanoAgarradera.height() - 7)
                    datos.agarradera.raise_()
            return False

        if isinstance(objeto, QSizeGrip) and tipo == QEvent.MouseButtonPress:
            self.distribucionAutomatica = False
            return False

        datos = self._panelDeBarra(objeto)
        if datos is None:
            return False

        if tipo == QEvent.MouseButtonDblClick:
            self.alternarMaximizar(datos.clave)
            return True
        if tipo == QEvent.MouseButtonPress and evento.button() == Qt.LeftButton:
            self.area.setActiveSubWindow(datos.subventana)
            if not datos.subventana.isMaximized():
                self._arrastre = (datos, evento.globalPosition().toPoint(), datos.subventana.pos())
            return True
        if tipo == QEvent.MouseMove and self._arrastre and evento.buttons() & Qt.LeftButton:
            datosArrastre, inicioCursor, inicioVentana = self._arrastre
            nueva = inicioVentana + (evento.globalPosition().toPoint() - inicioCursor)
            area = self.area.viewport().rect()
            ancho = datosArrastre.subventana.width()
            nueva = QPoint(min(max(nueva.x(), -(ancho - 120)), area.width() - 120),
                           min(max(nueva.y(), 0), area.height() - 40))
            if nueva != datosArrastre.subventana.pos():
                self.distribucionAutomatica = False
                datosArrastre.subventana.move(nueva)
            return True
        if tipo == QEvent.MouseButtonRelease:
            self._arrastre = None
            return False
        return False
