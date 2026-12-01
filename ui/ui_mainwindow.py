# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QFrame, QGridLayout, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMdiArea,
    QMenu, QMenuBar, QPlainTextEdit, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QSpinBox,
    QStackedWidget, QTableView, QToolButton, QTreeWidget,
    QTreeWidgetItem, QVBoxLayout, QWidget)
from . import recursos_rc

class Ui_VentanaPrincipal(object):
    def setupUi(self, VentanaPrincipal):
        if not VentanaPrincipal.objectName():
            VentanaPrincipal.setObjectName(u"VentanaPrincipal")
        VentanaPrincipal.resize(1400, 900)
        VentanaPrincipal.setMinimumSize(QSize(1000, 640))
        icon = QIcon()
        icon.addFile(u":/iconos/computadora.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        VentanaPrincipal.setWindowIcon(icon)
        VentanaPrincipal.setStyleSheet(u"/* =====================================================================\n"
"   Analizador de tr\u00e1fico de red Sniffer - hoja de estilos (solo presentaci\u00f3n)\n"
"   Fuentes pixel: Silkscreen (t\u00edtulos) y DotGothic16 (botones)\n"
"   Paleta: Snow #FFF3F2 \u00b7 Pastel Petal #FFCAE4 \u00b7 Electric Rose #F10291\n"
"           Dark Raspberry #89235B \u00b7 Mahogany #3A0F24 \u00b7 lavanda #CDBEFA\n"
"   ===================================================================== */\n"
"QWidget {\n"
"    color: #3A0F24;\n"
"    font-family: \"Segoe UI\", \"Noto Sans\", sans-serif;\n"
"    font-size: 10pt;\n"
"}\n"
"QMainWindow {\n"
"    background-color: #FFF3F2;\n"
"}\n"
"QWidget#centralwidget {\n"
"    background-color: #FFF3F2;\n"
"    background-image: url(:/fondos/puntos.png);\n"
"}\n"
"\n"
"/* ---------- Encabezado ---------- */\n"
"QLabel#lblTituloApp {\n"
"    font-family: \"Silkscreen\";\n"
"    font-size: 25pt;\n"
"    font-weight: normal;\n"
"    color: #89235B;\n"
"}\n"
"QLabel#lblSubtituloApp {\n"
""
                        "    font-family: \"DotGothic16\";\n"
"    font-size: 12pt;\n"
"    color: #A8336F;\n"
"}\n"
"\n"
"/* ---------- Ventanas retro (cada secci\u00f3n) ---------- */\n"
"QFrame[clase=\"ventana\"] {\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #89235B;\n"
"    border-right-width: 5px;\n"
"    border-bottom-width: 5px;\n"
"}\n"
"QWidget[clase=\"barraTitulo\"] {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0 #FFB8DA, stop:1 #E3D4FF);\n"
"    border-bottom: 2px solid #89235B;\n"
"}\n"
"QLabel[clase=\"tituloVentana\"] {\n"
"    font-family: \"Silkscreen\";\n"
"    font-size: 11pt;\n"
"    font-weight: 700;\n"
"    color: #5A1240;\n"
"    background: transparent;\n"
"}\n"
"QWidget[clase=\"contenido\"] {\n"
"    background-color: #FFFFFF;\n"
"}\n"
"QLabel {\n"
"    background: transparent;\n"
"}\n"
"QLabel[clase=\"etiqueta\"] {\n"
"    color: #89235B;\n"
"    font-weight: 700;\n"
"}\n"
"\n"
"/* ---------- Campos ---------- */\n"
"QComboBox"
                        ", QLineEdit, QSpinBox {\n"
"    background-color: #FFFFFF;\n"
"    color: #3A0F24;\n"
"    border: 2px solid #E3A9C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 8px;\n"
"    min-height: 22px;\n"
"    selection-background-color: #F10291;\n"
"    selection-color: #FFFFFF;\n"
"}\n"
"QComboBox:hover, QLineEdit:hover, QSpinBox:hover {\n"
"    border-color: #F06AB0;\n"
"}\n"
"QComboBox:focus, QLineEdit:focus, QSpinBox:focus {\n"
"    border-color: #F10291;\n"
"    background-color: #FFFAFC;\n"
"}\n"
"QComboBox:disabled, QLineEdit:disabled, QSpinBox:disabled {\n"
"    background-color: #F7F0F3;\n"
"    color: #9C8792;\n"
"    border-color: #E6D3DD;\n"
"}\n"
"QComboBox::drop-down {\n"
"    border: none;\n"
"    border-left: 2px solid #E3A9C8;\n"
"    width: 24px;\n"
"    background-color: #FFE3F0;\n"
"}\n"
"QComboBox::down-arrow {\n"
"    image: url(:/iconos/flecha_abajo.png);\n"
"    width: 14px;\n"
"    height: 8px;\n"
"}\n"
"QComboBox::down-arrow:disabled, QSpinBox::up-arrow:disabled, QSpinBox::down-arrow:dis"
                        "abled {\n"
"    image: none;\n"
"}\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #89235B;\n"
"    selection-background-color: #FFCAE4;\n"
"    selection-color: #3A0F24;\n"
"    outline: none;\n"
"}\n"
"QLineEdit#txtFiltro {\n"
"    font-family: \"Cascadia Mono\", \"Consolas\", \"DejaVu Sans Mono\", monospace;\n"
"}\n"
"QLineEdit#txtFiltro[valido=\"false\"] {\n"
"    border-color: #D7263D;\n"
"    background-color: #FFE8EC;\n"
"}\n"
"QSpinBox::up-button, QSpinBox::down-button {\n"
"    background-color: #FFE3F0;\n"
"    border-left: 2px solid #E3A9C8;\n"
"    width: 20px;\n"
"}\n"
"QSpinBox::up-button:hover, QSpinBox::down-button:hover {\n"
"    background-color: #FFCAE4;\n"
"}\n"
"QSpinBox::up-arrow {\n"
"    image: url(:/iconos/flecha_arriba.png);\n"
"    width: 10px;\n"
"    height: 6px;\n"
"}\n"
"QSpinBox::down-arrow {\n"
"    image: url(:/iconos/flecha_abajo.png);\n"
"    width: 10px;\n"
"    height: 6px;\n"
"}\n"
"\n"
"/* ---------- Casillas ---------- */\n"
""
                        "QCheckBox {\n"
"    spacing: 7px;\n"
"    color: #5A1240;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 14px;\n"
"    height: 14px;\n"
"    border: 2px solid #89235B;\n"
"    background-color: #FFFFFF;\n"
"}\n"
"QCheckBox::indicator:hover {\n"
"    background-color: #FFE3F0;\n"
"}\n"
"QCheckBox::indicator:checked {\n"
"    background-color: #F10291;\n"
"    image: url(:/iconos/casilla.png);\n"
"}\n"
"QCheckBox:disabled {\n"
"    color: #B8A5AF;\n"
"}\n"
"\n"
"/* ---------- Botones (con sombra pixelada) ---------- */\n"
"QPushButton {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 12pt;\n"
"    color: #5A1240;\n"
"    background-color: #FFE3F0;\n"
"    border: 2px solid #89235B;\n"
"    border-right-width: 4px;\n"
"    border-bottom-width: 4px;\n"
"    padding: 4px 14px 4px 10px;\n"
"    min-height: 24px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #FFCAE4;\n"
"}\n"
"QPushButton:pressed {\n"
"    border-right-width: 2px;\n"
"    border-bottom-width: 2px;\n"
"    border-left-width: 4px;\n"
""
                        "    border-top-width: 4px;\n"
"}\n"
"QPushButton:disabled {\n"
"    color: #B8A5AF;\n"
"    background-color: #F7F0F3;\n"
"    border-color: #D9C6CF;\n"
"}\n"
"QPushButton#btnIniciar:enabled {\n"
"    background-color: #F10291;\n"
"    color: #FFFFFF;\n"
"}\n"
"QPushButton#btnIniciar:enabled:hover {\n"
"    background-color: #FF2BA6;\n"
"}\n"
"QPushButton#btnDetener:enabled {\n"
"    background-color: #89235B;\n"
"    color: #FFFFFF;\n"
"}\n"
"QPushButton#btnDetener:enabled:hover {\n"
"    background-color: #A12D6D;\n"
"}\n"
"QPushButton#btnGuardarPcap:enabled {\n"
"    background-color: #E3D4FF;\n"
"    color: #3B2775;\n"
"}\n"
"QPushButton#btnGuardarPcap:enabled:hover {\n"
"    background-color: #D3BFFF;\n"
"}\n"
"\n"
"/* ---------- Indicador de estado y contador ---------- */\n"
"QLabel#lblEstado {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 12pt;\n"
"    padding: 3px 12px;\n"
"    border: 2px solid #89235B;\n"
"    background-color: #EEE6FF;\n"
"    color: #4B3A8F;\n"
"}\n"
"QLabel#lblEstado[e"
                        "stado=\"capturando\"] {\n"
"    background-color: #F10291;\n"
"    color: #FFFFFF;\n"
"}\n"
"QLabel#lblEstado[estado=\"error\"] {\n"
"    background-color: #3A0F24;\n"
"    color: #FFCAE4;\n"
"}\n"
"QLabel#lblContador {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 15pt;\n"
"    color: #89235B;\n"
"    padding: 0 4px;\n"
"}\n"
"\n"
"/* ---------- Tabla, \u00e1rbol y carga \u00fatil ---------- */\n"
"QTableView, QTreeWidget {\n"
"    background-color: #FFFFFF;\n"
"    alternate-background-color: #FFF8FB;\n"
"    color: #3A0F24;\n"
"    border: none;\n"
"    gridline-color: #F6D9E7;\n"
"    selection-background-color: #F10291;\n"
"    selection-color: #FFFFFF;\n"
"    outline: none;\n"
"}\n"
"QTableView {\n"
"    font-family: \"Cascadia Mono\", \"Consolas\", \"DejaVu Sans Mono\", monospace;\n"
"    font-size: 9pt;\n"
"}\n"
"QTreeWidget {\n"
"    font-size: 9.5pt;\n"
"}\n"
"QTreeWidget::item {\n"
"    padding: 1px 0;\n"
"}\n"
"QTreeWidget::item:hover, QTableView::item:hover {\n"
"    background-color: "
                        "#FFE3F0;\n"
"    color: #3A0F24;\n"
"}\n"
"QTreeWidget::item:selected, QTableView::item:selected {\n"
"    background-color: #F10291;\n"
"    color: #FFFFFF;\n"
"}\n"
"QHeaderView::section {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 10.5pt;\n"
"    background-color: #FFE3F0;\n"
"    color: #5A1240;\n"
"    padding: 4px 6px;\n"
"    border: none;\n"
"    border-right: 1px solid #F3B5D2;\n"
"    border-bottom: 2px solid #89235B;\n"
"}\n"
"QPlainTextEdit#txtPayload {\n"
"    font-family: \"Cascadia Mono\", \"Consolas\", \"DejaVu Sans Mono\", monospace;\n"
"    font-size: 9.5pt;\n"
"    background-color: #2B0B20;\n"
"    color: #FFD3E8;\n"
"    border: none;\n"
"    padding: 6px;\n"
"    selection-background-color: #F10291;\n"
"    selection-color: #FFFFFF;\n"
"}\n"
"\n"
"/* ---------- Barras de desplazamiento ---------- */\n"
"QScrollBar:vertical {\n"
"    background: #FFF3F7;\n"
"    width: 14px;\n"
"    border-left: 2px solid #F3C6DB;\n"
"}\n"
"QScrollBar:horizontal {\n"
"    background: #FFF3F7;"
                        "\n"
"    height: 14px;\n"
"    border-top: 2px solid #F3C6DB;\n"
"}\n"
"QScrollBar::handle:vertical, QScrollBar::handle:horizontal {\n"
"    background: #FFB8DA;\n"
"    border: 2px solid #89235B;\n"
"    min-height: 26px;\n"
"    min-width: 26px;\n"
"}\n"
"QScrollBar::handle:hover {\n"
"    background: #F06AB0;\n"
"}\n"
"QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {\n"
"    width: 0;\n"
"    height: 0;\n"
"    background: none;\n"
"}\n"
"QPlainTextEdit#txtPayload QScrollBar:vertical, QPlainTextEdit#txtPayload QScrollBar:horizontal {\n"
"    background: #3A1230;\n"
"    border-color: #5A1F49;\n"
"}\n"
"\n"
"/* ---------- Divisores, barra de estado, mensajes ---------- */\n"
"QSplitter::handle {\n"
"    background: transparent;\n"
"}\n"
"QSplitter::handle:hover {\n"
"    background-color: #FFCAE4;\n"
"}\n"
"QStatusBar {\n"
"    background-color: #FFCAE4;\n"
"    color: #5A1240;\n"
"    border-top: 2px solid #89235B;\n"
"}\n"
"QStatusBar QLabel {\n"
"    padding: 0 8px;"
                        "\n"
"    color: #5A1240;\n"
"}\n"
"QToolTip {\n"
"    background-color: #FFF3F2;\n"
"    color: #3A0F24;\n"
"    border: 2px solid #89235B;\n"
"    padding: 4px;\n"
"}\n"
"QMessageBox, QDialog {\n"
"    background-color: #FFF3F2;\n"
"}\n"
"QMessageBox QLabel {\n"
"    color: #3A0F24;\n"
"}\n"
"QDialogButtonBox QPushButton, QMessageBox QPushButton {\n"
"    font-size: 11pt;\n"
"    min-width: 80px;\n"
"    padding: 4px 12px;\n"
"}\n"
"QProgressBar {\n"
"    border: 2px solid #89235B;\n"
"    background-color: #FFFFFF;\n"
"    color: #5A1240;\n"
"    text-align: center;\n"
"    font-family: \"DotGothic16\";\n"
"    min-height: 18px;\n"
"}\n"
"QProgressBar::chunk {\n"
"    background-color: #F10291;\n"
"    width: 10px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"/* ---------- Ventana activa / inactiva (paneles del escritorio) ---------- */\n"
"QWidget[clase=\"barraTitulo\"][activa=\"false\"] {\n"
"    background-color: #F7EAF1;\n"
"    border-bottom: 2px solid #B98AA4;\n"
"}\n"
"QWidget[clase=\"barraTitulo\"][activa=\"f"
                        "alse\"] QLabel[clase=\"tituloVentana\"] {\n"
"    color: #A0708C;\n"
"}\n"
"QFrame[clase=\"ventana\"][activa=\"false\"] {\n"
"    border-color: #B98AA4;\n"
"}\n"
"QToolButton[clase=\"botonTitulo\"] {\n"
"    background: transparent;\n"
"    border: none;\n"
"    padding: 0px;\n"
"    margin: 0px;\n"
"}\n"
"QToolButton[clase=\"botonTitulo\"]:hover {\n"
"    background-color: #FFFFFF;\n"
"}\n"
"QToolButton[clase=\"botonTitulo\"]:pressed {\n"
"    padding: 1px 0px 0px 1px;\n"
"}\n"
"QSizeGrip {\n"
"    image: url(:/iconos/agarradera.png);\n"
"    width: 14px;\n"
"    height: 14px;\n"
"}\n"
"\n"
"/* ---------- Men\u00fas ---------- */\n"
"QMenuBar {\n"
"    background-color: #FFE3F0;\n"
"    border-bottom: 2px solid #89235B;\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 11pt;\n"
"    padding: 2px 6px;\n"
"}\n"
"QMenuBar::item {\n"
"    background: transparent;\n"
"    padding: 4px 12px;\n"
"    color: #5A1240;\n"
"}\n"
"QMenuBar::item:selected, QMenuBar::item:pressed {\n"
"    background-color: #F10291;"
                        "\n"
"    color: #FFFFFF;\n"
"}\n"
"QMenu {\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #89235B;\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 11pt;\n"
"    padding: 4px;\n"
"}\n"
"QMenu::item {\n"
"    padding: 5px 26px 5px 10px;\n"
"    color: #3A0F24;\n"
"}\n"
"QMenu::item:selected {\n"
"    background-color: #FFCAE4;\n"
"    color: #3A0F24;\n"
"}\n"
"QMenu::item:disabled {\n"
"    color: #B8A5AF;\n"
"}\n"
"QMenu::separator {\n"
"    height: 2px;\n"
"    background: #F3C6DB;\n"
"    margin: 4px 6px;\n"
"}\n"
"QMenu::indicator:checked {\n"
"    image: url(:/iconos/casilla.png);\n"
"    background-color: #F10291;\n"
"    border: 2px solid #89235B;\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"QMenu::indicator:unchecked {\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #89235B;\n"
"    width: 10px;\n"
"    height: 10px;\n"
"}\n"
"\n"
"/* ---------- Barra de tareas ---------- */\n"
"QFrame[clase=\"barraTareas\"] {\n"
"    background-color: #FFCAE4;\n"
"    border-t"
                        "op: 2px solid #89235B;\n"
"}\n"
"QToolButton#btnInicio {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 12pt;\n"
"    color: #FFFFFF;\n"
"    background-color: #F10291;\n"
"    border: 2px solid #89235B;\n"
"    border-right-width: 4px;\n"
"    border-bottom-width: 4px;\n"
"    padding: 2px 12px 2px 8px;\n"
"}\n"
"QToolButton#btnInicio:hover, QToolButton#btnInicio:pressed {\n"
"    background-color: #FF2BA6;\n"
"}\n"
"QToolButton#btnInicio::menu-indicator {\n"
"    image: none;\n"
"}\n"
"QToolButton[clase=\"chip\"] {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 11pt;\n"
"    color: #5A1240;\n"
"    background-color: #FFE3F0;\n"
"    border: 2px solid #89235B;\n"
"    border-right-width: 4px;\n"
"    border-bottom-width: 4px;\n"
"    padding: 2px 10px 2px 6px;\n"
"}\n"
"QToolButton[clase=\"chip\"]:hover {\n"
"    background-color: #FFF3F8;\n"
"}\n"
"QToolButton[clase=\"chip\"]:checked {\n"
"    background-color: #FFFFFF;\n"
"    border-right-width: 2px;\n"
"    border-bottom-width: 2px;\n"
""
                        "    border-left-width: 4px;\n"
"    border-top-width: 4px;\n"
"}\n"
"QLabel#lblMensaje, QLabel#lblMemoria {\n"
"    color: #5A1240;\n"
"    padding: 0 6px;\n"
"}\n"
"\n"
"/* ---------- Encabezado ---------- */\n"
"QLabel#lblRedActual {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 11pt;\n"
"    color: #5A1240;\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #89235B;\n"
"    border-right-width: 4px;\n"
"    border-bottom-width: 4px;\n"
"    padding: 3px 12px;\n"
"}\n"
"\n"
"/* ---------- Estad\u00edsticas ---------- */\n"
"QLabel[clase=\"valorEstadistica\"] {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 13pt;\n"
"    color: #89235B;\n"
"}\n"
"QLabel[clase=\"nombreEstadistica\"] {\n"
"    color: #7A4A66;\n"
"    font-size: 9pt;\n"
"}\n"
"QFrame[clase=\"cajaEstadistica\"] {\n"
"    background-color: #FFF6FA;\n"
"    border: 2px dashed #E3A9C8;\n"
"}\n"
"QLabel[clase=\"subtitulo\"] {\n"
"    font-family: \"Silkscreen\";\n"
"    font-size: 9pt;\n"
"    color: #89235B;\n"
"}\n"
"G"
                        "raficaActividad {\n"
"    qproperty-colorBarra: #F10291;\n"
"    qproperty-colorBarraSuave: #FFB8DA;\n"
"    qproperty-colorFondo: #FFF8FB;\n"
"    qproperty-colorGuia: #F6D9E7;\n"
"}\n"
"GraficaProtocolos {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 10pt;\n"
"    qproperty-colorTexto: #3A0F24;\n"
"    qproperty-colorPista: #FFF0F7;\n"
"    qproperty-colorBorde: #89235B;\n"
"}\n"
"\n"
"/* ---------- Selector de red ---------- */\n"
"QFrame[clase=\"tarjeta\"] {\n"
"    background-color: #FFFFFF;\n"
"    border: 2px solid #E3A9C8;\n"
"    border-right-width: 4px;\n"
"    border-bottom-width: 4px;\n"
"}\n"
"QFrame[clase=\"tarjeta\"]:hover {\n"
"    border-color: #F06AB0;\n"
"    background-color: #FFFAFC;\n"
"}\n"
"QFrame[clase=\"tarjeta\"][seleccionada=\"true\"] {\n"
"    border-color: #F10291;\n"
"    background-color: #FFF0F7;\n"
"}\n"
"QLabel#lblNombreRed {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 13pt;\n"
"    color: #3A0F24;\n"
"}\n"
"QLabel#lblDetalleRed, QLabel#lblRitmo {\n"
""
                        "    color: #7A4A66;\n"
"    font-size: 9pt;\n"
"}\n"
"QLabel[clase=\"insignia\"] {\n"
"    font-family: \"DotGothic16\";\n"
"    font-size: 10pt;\n"
"    color: #FFFFFF;\n"
"    background-color: #F10291;\n"
"    border: 2px solid #89235B;\n"
"    padding: 0px 8px;\n"
"}\n"
"QFrame[clase=\"panelInfo\"] {\n"
"    background-color: #FFF8FB;\n"
"    border: 2px dashed #E3A9C8;\n"
"}\n"
"QLabel#lblPregunta, QLabel#lblInfoNombre {\n"
"    font-family: \"Silkscreen\";\n"
"    font-size: 14pt;\n"
"    color: #89235B;\n"
"}\n"
"QLabel#lblAyudaSelector, QLabel#lblInfoDescripcion {\n"
"    color: #7A4A66;\n"
"}\n"
"QLabel[clase=\"dato\"] {\n"
"    font-family: \"Cascadia Mono\", \"Consolas\", \"DejaVu Sans Mono\", monospace;\n"
"    color: #3A0F24;\n"
"}\n"
"QScrollArea, QWidget#contenedorTarjetas {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"QWidget#contenidoDesplazableEstadisticas {\n"
"    background-color: #FFFFFF;\n"
"}\n"
"QPushButton#btnAnalizar:enabled {\n"
"    background-color: #F10291;\n"
""
                        "    color: #FFFFFF;\n"
"}\n"
"QPushButton#btnAnalizar:enabled:hover {\n"
"    background-color: #FF2BA6;\n"
"}\n"
"")
        self.actionElegirRed = QAction(VentanaPrincipal)
        self.actionElegirRed.setObjectName(u"actionElegirRed")
        icon1 = QIcon()
        icon1.addFile(u":/iconos/red_inalambrica.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionElegirRed.setIcon(icon1)
#if QT_CONFIG(shortcut)
        self.actionElegirRed.setShortcut(u"Ctrl+N")
#endif // QT_CONFIG(shortcut)
        self.actionGuardarPcap = QAction(VentanaPrincipal)
        self.actionGuardarPcap.setObjectName(u"actionGuardarPcap")
        icon2 = QIcon()
        icon2.addFile(u":/iconos/guardar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionGuardarPcap.setIcon(icon2)
#if QT_CONFIG(shortcut)
        self.actionGuardarPcap.setShortcut(u"Ctrl+S")
#endif // QT_CONFIG(shortcut)
        self.actionSalir = QAction(VentanaPrincipal)
        self.actionSalir.setObjectName(u"actionSalir")
#if QT_CONFIG(shortcut)
        self.actionSalir.setShortcut(u"Ctrl+Q")
#endif // QT_CONFIG(shortcut)
        self.actionIniciar = QAction(VentanaPrincipal)
        self.actionIniciar.setObjectName(u"actionIniciar")
        icon3 = QIcon()
        icon3.addFile(u":/iconos/iniciar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionIniciar.setIcon(icon3)
#if QT_CONFIG(shortcut)
        self.actionIniciar.setShortcut(u"F5")
#endif // QT_CONFIG(shortcut)
        self.actionDetener = QAction(VentanaPrincipal)
        self.actionDetener.setObjectName(u"actionDetener")
        icon4 = QIcon()
        icon4.addFile(u":/iconos/detener.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionDetener.setIcon(icon4)
#if QT_CONFIG(shortcut)
        self.actionDetener.setShortcut(u"F6")
#endif // QT_CONFIG(shortcut)
        self.actionLimpiar = QAction(VentanaPrincipal)
        self.actionLimpiar.setObjectName(u"actionLimpiar")
        icon5 = QIcon()
        icon5.addFile(u":/iconos/limpiar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionLimpiar.setIcon(icon5)
#if QT_CONFIG(shortcut)
        self.actionLimpiar.setShortcut(u"Ctrl+L")
#endif // QT_CONFIG(shortcut)
        self.actionOrdenarVentanas = QAction(VentanaPrincipal)
        self.actionOrdenarVentanas.setObjectName(u"actionOrdenarVentanas")
        icon6 = QIcon()
        icon6.addFile(u":/iconos/actualizar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionOrdenarVentanas.setIcon(icon6)
#if QT_CONFIG(shortcut)
        self.actionOrdenarVentanas.setShortcut(u"Ctrl+R")
#endif // QT_CONFIG(shortcut)
        self.actionGuiaRapida = QAction(VentanaPrincipal)
        self.actionGuiaRapida.setObjectName(u"actionGuiaRapida")
#if QT_CONFIG(shortcut)
        self.actionGuiaRapida.setShortcut(u"F1")
#endif // QT_CONFIG(shortcut)
        self.actionDiagnostico = QAction(VentanaPrincipal)
        self.actionDiagnostico.setObjectName(u"actionDiagnostico")
        icon7 = QIcon()
        icon7.addFile(u":/iconos/validar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionDiagnostico.setIcon(icon7)
        self.actionAcercaDe = QAction(VentanaPrincipal)
        self.actionAcercaDe.setObjectName(u"actionAcercaDe")
        icon8 = QIcon()
        icon8.addFile(u":/iconos/computadora_32.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.actionAcercaDe.setIcon(icon8)
        self.centralwidget = QWidget(VentanaPrincipal)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutCentral = QVBoxLayout(self.centralwidget)
        self.layoutCentral.setSpacing(6)
        self.layoutCentral.setObjectName(u"layoutCentral")
        self.layoutCentral.setContentsMargins(0, 8, 0, 0)
        self.layoutEncabezado = QHBoxLayout()
        self.layoutEncabezado.setSpacing(12)
        self.layoutEncabezado.setObjectName(u"layoutEncabezado")
        self.layoutEncabezado.setContentsMargins(4, 0, 4, 0)
        self.lblLogo = QLabel(self.centralwidget)
        self.lblLogo.setObjectName(u"lblLogo")
        self.lblLogo.setPixmap(QPixmap(u":/iconos/computadora.png"))

        self.layoutEncabezado.addWidget(self.lblLogo)

        self.layoutTitulos = QVBoxLayout()
        self.layoutTitulos.setSpacing(0)
        self.layoutTitulos.setObjectName(u"layoutTitulos")
        self.lblTituloApp = QLabel(self.centralwidget)
        self.lblTituloApp.setObjectName(u"lblTituloApp")
        self.lblTituloApp.setTextFormat(Qt.RichText)

        self.layoutTitulos.addWidget(self.lblTituloApp)

        self.lblSubtituloApp = QLabel(self.centralwidget)
        self.lblSubtituloApp.setObjectName(u"lblSubtituloApp")

        self.layoutTitulos.addWidget(self.lblSubtituloApp)


        self.layoutEncabezado.addLayout(self.layoutTitulos)

        self.espaciadorEncabezado = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutEncabezado.addItem(self.espaciadorEncabezado)

        self.lblRedActual = QLabel(self.centralwidget)
        self.lblRedActual.setObjectName(u"lblRedActual")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lblRedActual.sizePolicy().hasHeightForWidth())
        self.lblRedActual.setSizePolicy(sizePolicy)

        self.layoutEncabezado.addWidget(self.lblRedActual)


        self.layoutCentral.addLayout(self.layoutEncabezado)

        self.areaEscritorio = QMdiArea(self.centralwidget)
        self.areaEscritorio.setObjectName(u"areaEscritorio")
        self.areaEscritorio.setProperty(u"imagenFondo", u":/fondos/puntos.png")
        self.areaEscritorio.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.areaEscritorio.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.areaEscritorio.setFrameShape(QFrame.NoFrame)

        self.layoutCentral.addWidget(self.areaEscritorio)

        self.barraTareas = QFrame(self.centralwidget)
        self.barraTareas.setObjectName(u"barraTareas")
        self.barraTareas.setProperty(u"clase", u"barraTareas")
        self.layoutBarraTareas = QHBoxLayout(self.barraTareas)
        self.layoutBarraTareas.setSpacing(8)
        self.layoutBarraTareas.setObjectName(u"layoutBarraTareas")
        self.layoutBarraTareas.setContentsMargins(8, 5, 8, 5)
        self.btnInicio = QToolButton(self.barraTareas)
        self.btnInicio.setObjectName(u"btnInicio")
        self.btnInicio.setIcon(icon6)
        self.btnInicio.setIconSize(QSize(26, 26))
        self.btnInicio.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.btnInicio.setPopupMode(QToolButton.InstantPopup)

        self.layoutBarraTareas.addWidget(self.btnInicio)

        self.contenedorChips = QWidget(self.barraTareas)
        self.contenedorChips.setObjectName(u"contenedorChips")
        self.layoutChips = QHBoxLayout(self.contenedorChips)
        self.layoutChips.setSpacing(6)
        self.layoutChips.setObjectName(u"layoutChips")
        self.layoutChips.setContentsMargins(0, 0, 0, 0)

        self.layoutBarraTareas.addWidget(self.contenedorChips)

        self.espaciadorTareas = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraTareas.addItem(self.espaciadorTareas)

        self.lblMensaje = QLabel(self.barraTareas)
        self.lblMensaje.setObjectName(u"lblMensaje")

        self.layoutBarraTareas.addWidget(self.lblMensaje)

        self.lblMemoria = QLabel(self.barraTareas)
        self.lblMemoria.setObjectName(u"lblMemoria")

        self.layoutBarraTareas.addWidget(self.lblMemoria)


        self.layoutCentral.addWidget(self.barraTareas)

        self.pilaPaneles = QStackedWidget(self.centralwidget)
        self.pilaPaneles.setObjectName(u"pilaPaneles")
        self.paginaConfiguracion = QWidget()
        self.paginaConfiguracion.setObjectName(u"paginaConfiguracion")
        self.layoutPaginaConfiguracion = QVBoxLayout(self.paginaConfiguracion)
        self.layoutPaginaConfiguracion.setObjectName(u"layoutPaginaConfiguracion")
        self.layoutPaginaConfiguracion.setContentsMargins(0, 0, 0, 0)
        self.panelConfiguracion = QFrame(self.paginaConfiguracion)
        self.panelConfiguracion.setObjectName(u"panelConfiguracion")
        self.panelConfiguracion.setProperty(u"clase", u"ventana")
        self.panelConfiguracion.setProperty(u"activa", u"true")
        self.layoutPanelConfiguracion = QVBoxLayout(self.panelConfiguracion)
        self.layoutPanelConfiguracion.setSpacing(0)
        self.layoutPanelConfiguracion.setObjectName(u"layoutPanelConfiguracion")
        self.layoutPanelConfiguracion.setContentsMargins(0, 0, 0, 0)
        self.barraConfiguracion = QWidget(self.panelConfiguracion)
        self.barraConfiguracion.setObjectName(u"barraConfiguracion")
        self.barraConfiguracion.setProperty(u"clase", u"barraTitulo")
        self.barraConfiguracion.setProperty(u"activa", u"true")
        self.barraConfiguracion.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraConfiguracion = QHBoxLayout(self.barraConfiguracion)
        self.layoutBarraConfiguracion.setSpacing(6)
        self.layoutBarraConfiguracion.setObjectName(u"layoutBarraConfiguracion")
        self.layoutBarraConfiguracion.setContentsMargins(8, 3, 6, 3)
        self.lblIconoConfiguracion = QLabel(self.barraConfiguracion)
        self.lblIconoConfiguracion.setObjectName(u"lblIconoConfiguracion")
        self.lblIconoConfiguracion.setPixmap(QPixmap(u":/iconos/panel_configuracion.png"))

        self.layoutBarraConfiguracion.addWidget(self.lblIconoConfiguracion)

        self.lblTituloConfiguracion = QLabel(self.barraConfiguracion)
        self.lblTituloConfiguracion.setObjectName(u"lblTituloConfiguracion")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(1)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.lblTituloConfiguracion.sizePolicy().hasHeightForWidth())
        self.lblTituloConfiguracion.setSizePolicy(sizePolicy1)
        self.lblTituloConfiguracion.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraConfiguracion.addWidget(self.lblTituloConfiguracion)

        self.espaciadorBarraConfiguracion = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraConfiguracion.addItem(self.espaciadorBarraConfiguracion)

        self.btnMinimizarConfiguracion = QToolButton(self.barraConfiguracion)
        self.btnMinimizarConfiguracion.setObjectName(u"btnMinimizarConfiguracion")
        icon9 = QIcon()
        icon9.addFile(u":/iconos/boton_minimizar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnMinimizarConfiguracion.setIcon(icon9)
        self.btnMinimizarConfiguracion.setIconSize(QSize(18, 18))
        self.btnMinimizarConfiguracion.setAutoRaise(True)
        self.btnMinimizarConfiguracion.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimizarConfiguracion.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraConfiguracion.addWidget(self.btnMinimizarConfiguracion)

        self.btnMaximizarConfiguracion = QToolButton(self.barraConfiguracion)
        self.btnMaximizarConfiguracion.setObjectName(u"btnMaximizarConfiguracion")
        self.btnMaximizarConfiguracion.setProperty(u"iconoAlterno", u":/iconos/boton_restaurar.png")
        icon10 = QIcon()
        icon10.addFile(u":/iconos/boton_maximizar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnMaximizarConfiguracion.setIcon(icon10)
        self.btnMaximizarConfiguracion.setIconSize(QSize(18, 18))
        self.btnMaximizarConfiguracion.setAutoRaise(True)
        self.btnMaximizarConfiguracion.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximizarConfiguracion.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraConfiguracion.addWidget(self.btnMaximizarConfiguracion)

        self.btnCerrarConfiguracion = QToolButton(self.barraConfiguracion)
        self.btnCerrarConfiguracion.setObjectName(u"btnCerrarConfiguracion")
        icon11 = QIcon()
        icon11.addFile(u":/iconos/boton_cerrar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnCerrarConfiguracion.setIcon(icon11)
        self.btnCerrarConfiguracion.setIconSize(QSize(18, 18))
        self.btnCerrarConfiguracion.setAutoRaise(True)
        self.btnCerrarConfiguracion.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarConfiguracion.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraConfiguracion.addWidget(self.btnCerrarConfiguracion)


        self.layoutPanelConfiguracion.addWidget(self.barraConfiguracion)

        self.contenidoConfiguracion = QWidget(self.panelConfiguracion)
        self.contenidoConfiguracion.setObjectName(u"contenidoConfiguracion")
        self.contenidoConfiguracion.setProperty(u"clase", u"contenido")
        self.layoutContenidoConfiguracion = QVBoxLayout(self.contenidoConfiguracion)
        self.layoutContenidoConfiguracion.setSpacing(8)
        self.layoutContenidoConfiguracion.setObjectName(u"layoutContenidoConfiguracion")
        self.layoutContenidoConfiguracion.setContentsMargins(12, 10, 12, 10)
        self.layoutFilaInterfaz = QHBoxLayout()
        self.layoutFilaInterfaz.setSpacing(8)
        self.layoutFilaInterfaz.setObjectName(u"layoutFilaInterfaz")
        self.lblTituloInterfaz = QLabel(self.contenidoConfiguracion)
        self.lblTituloInterfaz.setObjectName(u"lblTituloInterfaz")
        self.lblTituloInterfaz.setMinimumSize(QSize(96, 0))
        self.lblTituloInterfaz.setProperty(u"clase", u"etiqueta")

        self.layoutFilaInterfaz.addWidget(self.lblTituloInterfaz)

        self.cmbInterfaz = QComboBox(self.contenidoConfiguracion)
        self.cmbInterfaz.setObjectName(u"cmbInterfaz")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(1)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.cmbInterfaz.sizePolicy().hasHeightForWidth())
        self.cmbInterfaz.setSizePolicy(sizePolicy2)

        self.layoutFilaInterfaz.addWidget(self.cmbInterfaz)

        self.btnElegirRed = QPushButton(self.contenidoConfiguracion)
        self.btnElegirRed.setObjectName(u"btnElegirRed")
        self.btnElegirRed.setIcon(icon1)
        self.btnElegirRed.setIconSize(QSize(24, 24))
        self.btnElegirRed.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutFilaInterfaz.addWidget(self.btnElegirRed)

        self.btnActualizarInterfaces = QPushButton(self.contenidoConfiguracion)
        self.btnActualizarInterfaces.setObjectName(u"btnActualizarInterfaces")
        self.btnActualizarInterfaces.setIcon(icon6)
        self.btnActualizarInterfaces.setIconSize(QSize(26, 26))
        self.btnActualizarInterfaces.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutFilaInterfaz.addWidget(self.btnActualizarInterfaces)

        self.espaciadorInterfaz = QSpacerItem(12, 10, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.layoutFilaInterfaz.addItem(self.espaciadorInterfaz)

        self.lblIconoEstado = QLabel(self.contenidoConfiguracion)
        self.lblIconoEstado.setObjectName(u"lblIconoEstado")
        self.lblIconoEstado.setPixmap(QPixmap(u":/iconos/corazon_vacio.png"))

        self.layoutFilaInterfaz.addWidget(self.lblIconoEstado)

        self.lblEstado = QLabel(self.contenidoConfiguracion)
        self.lblEstado.setObjectName(u"lblEstado")
        self.lblEstado.setMinimumSize(QSize(150, 30))
        self.lblEstado.setAlignment(Qt.AlignCenter)
        self.lblEstado.setProperty(u"estado", u"detenido")

        self.layoutFilaInterfaz.addWidget(self.lblEstado)

        self.lblContador = QLabel(self.contenidoConfiguracion)
        self.lblContador.setObjectName(u"lblContador")
        self.lblContador.setMinimumSize(QSize(150, 0))
        self.lblContador.setAlignment(Qt.AlignRight|Qt.AlignVCenter)

        self.layoutFilaInterfaz.addWidget(self.lblContador)


        self.layoutContenidoConfiguracion.addLayout(self.layoutFilaInterfaz)

        self.layoutFilaFiltro = QHBoxLayout()
        self.layoutFilaFiltro.setSpacing(8)
        self.layoutFilaFiltro.setObjectName(u"layoutFilaFiltro")
        self.lblTituloFiltro = QLabel(self.contenidoConfiguracion)
        self.lblTituloFiltro.setObjectName(u"lblTituloFiltro")
        self.lblTituloFiltro.setMinimumSize(QSize(96, 0))
        self.lblTituloFiltro.setProperty(u"clase", u"etiqueta")

        self.layoutFilaFiltro.addWidget(self.lblTituloFiltro)

        self.cmbFiltroPredefinido = QComboBox(self.contenidoConfiguracion)
        self.cmbFiltroPredefinido.setObjectName(u"cmbFiltroPredefinido")
        self.cmbFiltroPredefinido.setMinimumSize(QSize(250, 0))

        self.layoutFilaFiltro.addWidget(self.cmbFiltroPredefinido)

        self.txtFiltro = QLineEdit(self.contenidoConfiguracion)
        self.txtFiltro.setObjectName(u"txtFiltro")
        self.txtFiltro.setClearButtonEnabled(True)

        self.layoutFilaFiltro.addWidget(self.txtFiltro)

        self.btnValidarFiltro = QPushButton(self.contenidoConfiguracion)
        self.btnValidarFiltro.setObjectName(u"btnValidarFiltro")
        self.btnValidarFiltro.setIcon(icon7)
        self.btnValidarFiltro.setIconSize(QSize(24, 24))
        self.btnValidarFiltro.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutFilaFiltro.addWidget(self.btnValidarFiltro)

        self.chkPromiscuo = QCheckBox(self.contenidoConfiguracion)
        self.chkPromiscuo.setObjectName(u"chkPromiscuo")
        self.chkPromiscuo.setChecked(True)

        self.layoutFilaFiltro.addWidget(self.chkPromiscuo)


        self.layoutContenidoConfiguracion.addLayout(self.layoutFilaFiltro)

        self.layoutFilaBotones = QHBoxLayout()
        self.layoutFilaBotones.setSpacing(10)
        self.layoutFilaBotones.setObjectName(u"layoutFilaBotones")
        self.btnIniciar = QPushButton(self.contenidoConfiguracion)
        self.btnIniciar.setObjectName(u"btnIniciar")
        self.btnIniciar.setIcon(icon3)
        self.btnIniciar.setIconSize(QSize(24, 24))
        self.btnIniciar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutFilaBotones.addWidget(self.btnIniciar)

        self.btnDetener = QPushButton(self.contenidoConfiguracion)
        self.btnDetener.setObjectName(u"btnDetener")
        self.btnDetener.setIcon(icon4)
        self.btnDetener.setIconSize(QSize(24, 24))
        self.btnDetener.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnDetener.setEnabled(False)

        self.layoutFilaBotones.addWidget(self.btnDetener)

        self.btnLimpiar = QPushButton(self.contenidoConfiguracion)
        self.btnLimpiar.setObjectName(u"btnLimpiar")
        self.btnLimpiar.setIcon(icon5)
        self.btnLimpiar.setIconSize(QSize(24, 24))
        self.btnLimpiar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutFilaBotones.addWidget(self.btnLimpiar)

        self.btnGuardarPcap = QPushButton(self.contenidoConfiguracion)
        self.btnGuardarPcap.setObjectName(u"btnGuardarPcap")
        self.btnGuardarPcap.setIcon(icon2)
        self.btnGuardarPcap.setIconSize(QSize(24, 24))
        self.btnGuardarPcap.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnGuardarPcap.setEnabled(False)

        self.layoutFilaBotones.addWidget(self.btnGuardarPcap)

        self.espaciadorBotones = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFilaBotones.addItem(self.espaciadorBotones)

        self.lblTituloLimite = QLabel(self.contenidoConfiguracion)
        self.lblTituloLimite.setObjectName(u"lblTituloLimite")
        self.lblTituloLimite.setProperty(u"clase", u"etiqueta")

        self.layoutFilaBotones.addWidget(self.lblTituloLimite)

        self.spnLimiteMemoria = QSpinBox(self.contenidoConfiguracion)
        self.spnLimiteMemoria.setObjectName(u"spnLimiteMemoria")
        self.spnLimiteMemoria.setMinimum(100)
        self.spnLimiteMemoria.setMaximum(500000)
        self.spnLimiteMemoria.setSingleStep(1000)
        self.spnLimiteMemoria.setValue(10000)
        self.spnLimiteMemoria.setMinimumSize(QSize(100, 0))

        self.layoutFilaBotones.addWidget(self.spnLimiteMemoria)

        self.chkAutoDesplazar = QCheckBox(self.contenidoConfiguracion)
        self.chkAutoDesplazar.setObjectName(u"chkAutoDesplazar")
        self.chkAutoDesplazar.setChecked(True)

        self.layoutFilaBotones.addWidget(self.chkAutoDesplazar)


        self.layoutContenidoConfiguracion.addLayout(self.layoutFilaBotones)


        self.layoutPanelConfiguracion.addWidget(self.contenidoConfiguracion)


        self.layoutPaginaConfiguracion.addWidget(self.panelConfiguracion)

        self.pilaPaneles.addWidget(self.paginaConfiguracion)
        self.paginaPaquetes = QWidget()
        self.paginaPaquetes.setObjectName(u"paginaPaquetes")
        self.layoutPaginaPaquetes = QVBoxLayout(self.paginaPaquetes)
        self.layoutPaginaPaquetes.setObjectName(u"layoutPaginaPaquetes")
        self.layoutPaginaPaquetes.setContentsMargins(0, 0, 0, 0)
        self.panelPaquetes = QFrame(self.paginaPaquetes)
        self.panelPaquetes.setObjectName(u"panelPaquetes")
        self.panelPaquetes.setProperty(u"clase", u"ventana")
        self.panelPaquetes.setProperty(u"activa", u"true")
        self.layoutPanelPaquetes = QVBoxLayout(self.panelPaquetes)
        self.layoutPanelPaquetes.setSpacing(0)
        self.layoutPanelPaquetes.setObjectName(u"layoutPanelPaquetes")
        self.layoutPanelPaquetes.setContentsMargins(0, 0, 0, 0)
        self.barraPaquetes = QWidget(self.panelPaquetes)
        self.barraPaquetes.setObjectName(u"barraPaquetes")
        self.barraPaquetes.setProperty(u"clase", u"barraTitulo")
        self.barraPaquetes.setProperty(u"activa", u"true")
        self.barraPaquetes.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraPaquetes = QHBoxLayout(self.barraPaquetes)
        self.layoutBarraPaquetes.setSpacing(6)
        self.layoutBarraPaquetes.setObjectName(u"layoutBarraPaquetes")
        self.layoutBarraPaquetes.setContentsMargins(8, 3, 6, 3)
        self.lblIconoPaquetes = QLabel(self.barraPaquetes)
        self.lblIconoPaquetes.setObjectName(u"lblIconoPaquetes")
        self.lblIconoPaquetes.setPixmap(QPixmap(u":/iconos/panel_paquetes.png"))

        self.layoutBarraPaquetes.addWidget(self.lblIconoPaquetes)

        self.lblTituloPaquetes = QLabel(self.barraPaquetes)
        self.lblTituloPaquetes.setObjectName(u"lblTituloPaquetes")
        sizePolicy1.setHeightForWidth(self.lblTituloPaquetes.sizePolicy().hasHeightForWidth())
        self.lblTituloPaquetes.setSizePolicy(sizePolicy1)
        self.lblTituloPaquetes.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraPaquetes.addWidget(self.lblTituloPaquetes)

        self.espaciadorBarraPaquetes = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraPaquetes.addItem(self.espaciadorBarraPaquetes)

        self.btnMinimizarPaquetes = QToolButton(self.barraPaquetes)
        self.btnMinimizarPaquetes.setObjectName(u"btnMinimizarPaquetes")
        self.btnMinimizarPaquetes.setIcon(icon9)
        self.btnMinimizarPaquetes.setIconSize(QSize(18, 18))
        self.btnMinimizarPaquetes.setAutoRaise(True)
        self.btnMinimizarPaquetes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimizarPaquetes.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPaquetes.addWidget(self.btnMinimizarPaquetes)

        self.btnMaximizarPaquetes = QToolButton(self.barraPaquetes)
        self.btnMaximizarPaquetes.setObjectName(u"btnMaximizarPaquetes")
        self.btnMaximizarPaquetes.setProperty(u"iconoAlterno", u":/iconos/boton_restaurar.png")
        self.btnMaximizarPaquetes.setIcon(icon10)
        self.btnMaximizarPaquetes.setIconSize(QSize(18, 18))
        self.btnMaximizarPaquetes.setAutoRaise(True)
        self.btnMaximizarPaquetes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximizarPaquetes.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPaquetes.addWidget(self.btnMaximizarPaquetes)

        self.btnCerrarPaquetes = QToolButton(self.barraPaquetes)
        self.btnCerrarPaquetes.setObjectName(u"btnCerrarPaquetes")
        self.btnCerrarPaquetes.setIcon(icon11)
        self.btnCerrarPaquetes.setIconSize(QSize(18, 18))
        self.btnCerrarPaquetes.setAutoRaise(True)
        self.btnCerrarPaquetes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarPaquetes.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPaquetes.addWidget(self.btnCerrarPaquetes)


        self.layoutPanelPaquetes.addWidget(self.barraPaquetes)

        self.contenidoPaquetes = QWidget(self.panelPaquetes)
        self.contenidoPaquetes.setObjectName(u"contenidoPaquetes")
        self.contenidoPaquetes.setProperty(u"clase", u"contenido")
        self.layoutContenidoPaquetes = QVBoxLayout(self.contenidoPaquetes)
        self.layoutContenidoPaquetes.setSpacing(8)
        self.layoutContenidoPaquetes.setObjectName(u"layoutContenidoPaquetes")
        self.layoutContenidoPaquetes.setContentsMargins(0, 0, 0, 0)
        self.tblPaquetes = QTableView(self.contenidoPaquetes)
        self.tblPaquetes.setObjectName(u"tblPaquetes")
        self.tblPaquetes.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tblPaquetes.setAlternatingRowColors(False)
        self.tblPaquetes.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tblPaquetes.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tblPaquetes.setShowGrid(False)
        self.tblPaquetes.setWordWrap(False)
        self.tblPaquetes.setProperty(u"fondoTCP", u"#E6E9FF")
        self.tblPaquetes.setProperty(u"fondoUDP", u"#DDF5FB")
        self.tblPaquetes.setProperty(u"fondoICMP", u"#EFE4FF")
        self.tblPaquetes.setProperty(u"fondoDNS", u"#DDF7EA")
        self.tblPaquetes.setProperty(u"fondoHTTP", u"#FFF1C7")
        self.tblPaquetes.setProperty(u"fondoHTTPS", u"#FFE1EE")
        self.tblPaquetes.setProperty(u"fondoARP", u"#FFE7D6")
        self.tblPaquetes.setProperty(u"fondoIPv6", u"#F1EEF0")
        self.tblPaquetes.setProperty(u"colorProtocolo", u"#89235B")
        self.tblPaquetes.horizontalHeader().setStretchLastSection(True)
        self.tblPaquetes.verticalHeader().setVisible(False)
        self.tblPaquetes.verticalHeader().setDefaultSectionSize(23)

        self.layoutContenidoPaquetes.addWidget(self.tblPaquetes)


        self.layoutPanelPaquetes.addWidget(self.contenidoPaquetes)


        self.layoutPaginaPaquetes.addWidget(self.panelPaquetes)

        self.pilaPaneles.addWidget(self.paginaPaquetes)
        self.paginaDetalles = QWidget()
        self.paginaDetalles.setObjectName(u"paginaDetalles")
        self.layoutPaginaDetalles = QVBoxLayout(self.paginaDetalles)
        self.layoutPaginaDetalles.setObjectName(u"layoutPaginaDetalles")
        self.layoutPaginaDetalles.setContentsMargins(0, 0, 0, 0)
        self.panelDetalles = QFrame(self.paginaDetalles)
        self.panelDetalles.setObjectName(u"panelDetalles")
        self.panelDetalles.setProperty(u"clase", u"ventana")
        self.panelDetalles.setProperty(u"activa", u"true")
        self.layoutPanelDetalles = QVBoxLayout(self.panelDetalles)
        self.layoutPanelDetalles.setSpacing(0)
        self.layoutPanelDetalles.setObjectName(u"layoutPanelDetalles")
        self.layoutPanelDetalles.setContentsMargins(0, 0, 0, 0)
        self.barraDetalles = QWidget(self.panelDetalles)
        self.barraDetalles.setObjectName(u"barraDetalles")
        self.barraDetalles.setProperty(u"clase", u"barraTitulo")
        self.barraDetalles.setProperty(u"activa", u"true")
        self.barraDetalles.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraDetalles = QHBoxLayout(self.barraDetalles)
        self.layoutBarraDetalles.setSpacing(6)
        self.layoutBarraDetalles.setObjectName(u"layoutBarraDetalles")
        self.layoutBarraDetalles.setContentsMargins(8, 3, 6, 3)
        self.lblIconoDetalles = QLabel(self.barraDetalles)
        self.lblIconoDetalles.setObjectName(u"lblIconoDetalles")
        self.lblIconoDetalles.setPixmap(QPixmap(u":/iconos/panel_detalles.png"))

        self.layoutBarraDetalles.addWidget(self.lblIconoDetalles)

        self.lblTituloDetalles = QLabel(self.barraDetalles)
        self.lblTituloDetalles.setObjectName(u"lblTituloDetalles")
        sizePolicy1.setHeightForWidth(self.lblTituloDetalles.sizePolicy().hasHeightForWidth())
        self.lblTituloDetalles.setSizePolicy(sizePolicy1)
        self.lblTituloDetalles.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraDetalles.addWidget(self.lblTituloDetalles)

        self.espaciadorBarraDetalles = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraDetalles.addItem(self.espaciadorBarraDetalles)

        self.btnMinimizarDetalles = QToolButton(self.barraDetalles)
        self.btnMinimizarDetalles.setObjectName(u"btnMinimizarDetalles")
        self.btnMinimizarDetalles.setIcon(icon9)
        self.btnMinimizarDetalles.setIconSize(QSize(18, 18))
        self.btnMinimizarDetalles.setAutoRaise(True)
        self.btnMinimizarDetalles.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimizarDetalles.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraDetalles.addWidget(self.btnMinimizarDetalles)

        self.btnMaximizarDetalles = QToolButton(self.barraDetalles)
        self.btnMaximizarDetalles.setObjectName(u"btnMaximizarDetalles")
        self.btnMaximizarDetalles.setProperty(u"iconoAlterno", u":/iconos/boton_restaurar.png")
        self.btnMaximizarDetalles.setIcon(icon10)
        self.btnMaximizarDetalles.setIconSize(QSize(18, 18))
        self.btnMaximizarDetalles.setAutoRaise(True)
        self.btnMaximizarDetalles.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximizarDetalles.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraDetalles.addWidget(self.btnMaximizarDetalles)

        self.btnCerrarDetalles = QToolButton(self.barraDetalles)
        self.btnCerrarDetalles.setObjectName(u"btnCerrarDetalles")
        self.btnCerrarDetalles.setIcon(icon11)
        self.btnCerrarDetalles.setIconSize(QSize(18, 18))
        self.btnCerrarDetalles.setAutoRaise(True)
        self.btnCerrarDetalles.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarDetalles.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraDetalles.addWidget(self.btnCerrarDetalles)


        self.layoutPanelDetalles.addWidget(self.barraDetalles)

        self.contenidoDetalles = QWidget(self.panelDetalles)
        self.contenidoDetalles.setObjectName(u"contenidoDetalles")
        self.contenidoDetalles.setProperty(u"clase", u"contenido")
        self.layoutContenidoDetalles = QVBoxLayout(self.contenidoDetalles)
        self.layoutContenidoDetalles.setSpacing(8)
        self.layoutContenidoDetalles.setObjectName(u"layoutContenidoDetalles")
        self.layoutContenidoDetalles.setContentsMargins(0, 0, 0, 0)
        self.arbolDetalles = QTreeWidget(self.contenidoDetalles)
        self.arbolDetalles.setObjectName(u"arbolDetalles")
        self.arbolDetalles.setAlternatingRowColors(False)
        self.arbolDetalles.setUniformRowHeights(True)
        self.arbolDetalles.setColumnCount(2)
        self.arbolDetalles.setProperty(u"colorSeccion", u"#89235B")
        self.arbolDetalles.setProperty(u"fondoSeccion", u"#FFEAF4")
        self.arbolDetalles.setProperty(u"colorCampo", u"#7A4A66")
        self.arbolDetalles.setProperty(u"fuenteSeccion", u"Silkscreen")

        self.layoutContenidoDetalles.addWidget(self.arbolDetalles)


        self.layoutPanelDetalles.addWidget(self.contenidoDetalles)


        self.layoutPaginaDetalles.addWidget(self.panelDetalles)

        self.pilaPaneles.addWidget(self.paginaDetalles)
        self.paginaPayload = QWidget()
        self.paginaPayload.setObjectName(u"paginaPayload")
        self.layoutPaginaPayload = QVBoxLayout(self.paginaPayload)
        self.layoutPaginaPayload.setObjectName(u"layoutPaginaPayload")
        self.layoutPaginaPayload.setContentsMargins(0, 0, 0, 0)
        self.panelPayload = QFrame(self.paginaPayload)
        self.panelPayload.setObjectName(u"panelPayload")
        self.panelPayload.setProperty(u"clase", u"ventana")
        self.panelPayload.setProperty(u"activa", u"true")
        self.layoutPanelPayload = QVBoxLayout(self.panelPayload)
        self.layoutPanelPayload.setSpacing(0)
        self.layoutPanelPayload.setObjectName(u"layoutPanelPayload")
        self.layoutPanelPayload.setContentsMargins(0, 0, 0, 0)
        self.barraPayload = QWidget(self.panelPayload)
        self.barraPayload.setObjectName(u"barraPayload")
        self.barraPayload.setProperty(u"clase", u"barraTitulo")
        self.barraPayload.setProperty(u"activa", u"true")
        self.barraPayload.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraPayload = QHBoxLayout(self.barraPayload)
        self.layoutBarraPayload.setSpacing(6)
        self.layoutBarraPayload.setObjectName(u"layoutBarraPayload")
        self.layoutBarraPayload.setContentsMargins(8, 3, 6, 3)
        self.lblIconoPayload = QLabel(self.barraPayload)
        self.lblIconoPayload.setObjectName(u"lblIconoPayload")
        self.lblIconoPayload.setPixmap(QPixmap(u":/iconos/panel_payload.png"))

        self.layoutBarraPayload.addWidget(self.lblIconoPayload)

        self.lblTituloPayload = QLabel(self.barraPayload)
        self.lblTituloPayload.setObjectName(u"lblTituloPayload")
        sizePolicy1.setHeightForWidth(self.lblTituloPayload.sizePolicy().hasHeightForWidth())
        self.lblTituloPayload.setSizePolicy(sizePolicy1)
        self.lblTituloPayload.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraPayload.addWidget(self.lblTituloPayload)

        self.espaciadorBarraPayload = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraPayload.addItem(self.espaciadorBarraPayload)

        self.btnMinimizarPayload = QToolButton(self.barraPayload)
        self.btnMinimizarPayload.setObjectName(u"btnMinimizarPayload")
        self.btnMinimizarPayload.setIcon(icon9)
        self.btnMinimizarPayload.setIconSize(QSize(18, 18))
        self.btnMinimizarPayload.setAutoRaise(True)
        self.btnMinimizarPayload.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimizarPayload.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPayload.addWidget(self.btnMinimizarPayload)

        self.btnMaximizarPayload = QToolButton(self.barraPayload)
        self.btnMaximizarPayload.setObjectName(u"btnMaximizarPayload")
        self.btnMaximizarPayload.setProperty(u"iconoAlterno", u":/iconos/boton_restaurar.png")
        self.btnMaximizarPayload.setIcon(icon10)
        self.btnMaximizarPayload.setIconSize(QSize(18, 18))
        self.btnMaximizarPayload.setAutoRaise(True)
        self.btnMaximizarPayload.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximizarPayload.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPayload.addWidget(self.btnMaximizarPayload)

        self.btnCerrarPayload = QToolButton(self.barraPayload)
        self.btnCerrarPayload.setObjectName(u"btnCerrarPayload")
        self.btnCerrarPayload.setIcon(icon11)
        self.btnCerrarPayload.setIconSize(QSize(18, 18))
        self.btnCerrarPayload.setAutoRaise(True)
        self.btnCerrarPayload.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarPayload.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraPayload.addWidget(self.btnCerrarPayload)


        self.layoutPanelPayload.addWidget(self.barraPayload)

        self.contenidoPayload = QWidget(self.panelPayload)
        self.contenidoPayload.setObjectName(u"contenidoPayload")
        self.contenidoPayload.setProperty(u"clase", u"contenido")
        self.layoutContenidoPayload = QVBoxLayout(self.contenidoPayload)
        self.layoutContenidoPayload.setSpacing(8)
        self.layoutContenidoPayload.setObjectName(u"layoutContenidoPayload")
        self.layoutContenidoPayload.setContentsMargins(8, 8, 8, 8)
        self.chkTramaCompleta = QCheckBox(self.contenidoPayload)
        self.chkTramaCompleta.setObjectName(u"chkTramaCompleta")

        self.layoutContenidoPayload.addWidget(self.chkTramaCompleta)

        self.txtPayload = QPlainTextEdit(self.contenidoPayload)
        self.txtPayload.setObjectName(u"txtPayload")
        self.txtPayload.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.txtPayload.setReadOnly(True)

        self.layoutContenidoPayload.addWidget(self.txtPayload)


        self.layoutPanelPayload.addWidget(self.contenidoPayload)


        self.layoutPaginaPayload.addWidget(self.panelPayload)

        self.pilaPaneles.addWidget(self.paginaPayload)
        self.paginaEstadisticas = QWidget()
        self.paginaEstadisticas.setObjectName(u"paginaEstadisticas")
        self.layoutPaginaEstadisticas = QVBoxLayout(self.paginaEstadisticas)
        self.layoutPaginaEstadisticas.setObjectName(u"layoutPaginaEstadisticas")
        self.layoutPaginaEstadisticas.setContentsMargins(0, 0, 0, 0)
        self.panelEstadisticas = QFrame(self.paginaEstadisticas)
        self.panelEstadisticas.setObjectName(u"panelEstadisticas")
        self.panelEstadisticas.setProperty(u"clase", u"ventana")
        self.panelEstadisticas.setProperty(u"activa", u"true")
        self.layoutPanelEstadisticas = QVBoxLayout(self.panelEstadisticas)
        self.layoutPanelEstadisticas.setSpacing(0)
        self.layoutPanelEstadisticas.setObjectName(u"layoutPanelEstadisticas")
        self.layoutPanelEstadisticas.setContentsMargins(0, 0, 0, 0)
        self.barraEstadisticas = QWidget(self.panelEstadisticas)
        self.barraEstadisticas.setObjectName(u"barraEstadisticas")
        self.barraEstadisticas.setProperty(u"clase", u"barraTitulo")
        self.barraEstadisticas.setProperty(u"activa", u"true")
        self.barraEstadisticas.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraEstadisticas = QHBoxLayout(self.barraEstadisticas)
        self.layoutBarraEstadisticas.setSpacing(6)
        self.layoutBarraEstadisticas.setObjectName(u"layoutBarraEstadisticas")
        self.layoutBarraEstadisticas.setContentsMargins(8, 3, 6, 3)
        self.lblIconoEstadisticas = QLabel(self.barraEstadisticas)
        self.lblIconoEstadisticas.setObjectName(u"lblIconoEstadisticas")
        self.lblIconoEstadisticas.setPixmap(QPixmap(u":/iconos/panel_estadisticas.png"))

        self.layoutBarraEstadisticas.addWidget(self.lblIconoEstadisticas)

        self.lblTituloEstadisticas = QLabel(self.barraEstadisticas)
        self.lblTituloEstadisticas.setObjectName(u"lblTituloEstadisticas")
        sizePolicy1.setHeightForWidth(self.lblTituloEstadisticas.sizePolicy().hasHeightForWidth())
        self.lblTituloEstadisticas.setSizePolicy(sizePolicy1)
        self.lblTituloEstadisticas.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraEstadisticas.addWidget(self.lblTituloEstadisticas)

        self.espaciadorBarraEstadisticas = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraEstadisticas.addItem(self.espaciadorBarraEstadisticas)

        self.btnMinimizarEstadisticas = QToolButton(self.barraEstadisticas)
        self.btnMinimizarEstadisticas.setObjectName(u"btnMinimizarEstadisticas")
        self.btnMinimizarEstadisticas.setIcon(icon9)
        self.btnMinimizarEstadisticas.setIconSize(QSize(18, 18))
        self.btnMinimizarEstadisticas.setAutoRaise(True)
        self.btnMinimizarEstadisticas.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimizarEstadisticas.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraEstadisticas.addWidget(self.btnMinimizarEstadisticas)

        self.btnMaximizarEstadisticas = QToolButton(self.barraEstadisticas)
        self.btnMaximizarEstadisticas.setObjectName(u"btnMaximizarEstadisticas")
        self.btnMaximizarEstadisticas.setProperty(u"iconoAlterno", u":/iconos/boton_restaurar.png")
        self.btnMaximizarEstadisticas.setIcon(icon10)
        self.btnMaximizarEstadisticas.setIconSize(QSize(18, 18))
        self.btnMaximizarEstadisticas.setAutoRaise(True)
        self.btnMaximizarEstadisticas.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximizarEstadisticas.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraEstadisticas.addWidget(self.btnMaximizarEstadisticas)

        self.btnCerrarEstadisticas = QToolButton(self.barraEstadisticas)
        self.btnCerrarEstadisticas.setObjectName(u"btnCerrarEstadisticas")
        self.btnCerrarEstadisticas.setIcon(icon11)
        self.btnCerrarEstadisticas.setIconSize(QSize(18, 18))
        self.btnCerrarEstadisticas.setAutoRaise(True)
        self.btnCerrarEstadisticas.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarEstadisticas.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraEstadisticas.addWidget(self.btnCerrarEstadisticas)


        self.layoutPanelEstadisticas.addWidget(self.barraEstadisticas)

        self.contenidoEstadisticas = QWidget(self.panelEstadisticas)
        self.contenidoEstadisticas.setObjectName(u"contenidoEstadisticas")
        self.contenidoEstadisticas.setProperty(u"clase", u"contenido")
        self.layoutContenidoEstadisticas = QVBoxLayout(self.contenidoEstadisticas)
        self.layoutContenidoEstadisticas.setSpacing(8)
        self.layoutContenidoEstadisticas.setObjectName(u"layoutContenidoEstadisticas")
        self.layoutContenidoEstadisticas.setContentsMargins(0, 0, 0, 0)
        self.desplazamientoEstadisticas = QScrollArea(self.contenidoEstadisticas)
        self.desplazamientoEstadisticas.setObjectName(u"desplazamientoEstadisticas")
        self.desplazamientoEstadisticas.setWidgetResizable(True)
        self.desplazamientoEstadisticas.setFrameShape(QFrame.NoFrame)
        self.desplazamientoEstadisticas.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.contenidoDesplazableEstadisticas = QWidget()
        self.contenidoDesplazableEstadisticas.setObjectName(u"contenidoDesplazableEstadisticas")
        self.contenidoDesplazableEstadisticas.setGeometry(QRect(0, 0, 300, 420))
        self.layoutContenidoDesplazable = QVBoxLayout(self.contenidoDesplazableEstadisticas)
        self.layoutContenidoDesplazable.setSpacing(8)
        self.layoutContenidoDesplazable.setObjectName(u"layoutContenidoDesplazable")
        self.layoutContenidoDesplazable.setContentsMargins(10, 10, 10, 10)
        self.layoutCajasEstadisticas = QGridLayout()
        self.layoutCajasEstadisticas.setObjectName(u"layoutCajasEstadisticas")
        self.layoutCajasEstadisticas.setHorizontalSpacing(6)
        self.layoutCajasEstadisticas.setVerticalSpacing(6)
        self.cajaTotal = QFrame(self.contenidoDesplazableEstadisticas)
        self.cajaTotal.setObjectName(u"cajaTotal")
        self.cajaTotal.setProperty(u"clase", u"cajaEstadistica")
        self.layoutCajaTotal = QVBoxLayout(self.cajaTotal)
        self.layoutCajaTotal.setSpacing(0)
        self.layoutCajaTotal.setObjectName(u"layoutCajaTotal")
        self.layoutCajaTotal.setContentsMargins(6, 6, 6, 6)
        self.lblValorTotal = QLabel(self.cajaTotal)
        self.lblValorTotal.setObjectName(u"lblValorTotal")
        self.lblValorTotal.setAlignment(Qt.AlignCenter)
        self.lblValorTotal.setProperty(u"clase", u"valorEstadistica")

        self.layoutCajaTotal.addWidget(self.lblValorTotal)

        self.lblNombreTotal = QLabel(self.cajaTotal)
        self.lblNombreTotal.setObjectName(u"lblNombreTotal")
        self.lblNombreTotal.setAlignment(Qt.AlignCenter)
        self.lblNombreTotal.setProperty(u"clase", u"nombreEstadistica")

        self.layoutCajaTotal.addWidget(self.lblNombreTotal)


        self.layoutCajasEstadisticas.addWidget(self.cajaTotal, 0, 0, 1, 1)

        self.cajaBytes = QFrame(self.contenidoDesplazableEstadisticas)
        self.cajaBytes.setObjectName(u"cajaBytes")
        self.cajaBytes.setProperty(u"clase", u"cajaEstadistica")
        self.layoutCajaBytes = QVBoxLayout(self.cajaBytes)
        self.layoutCajaBytes.setSpacing(0)
        self.layoutCajaBytes.setObjectName(u"layoutCajaBytes")
        self.layoutCajaBytes.setContentsMargins(6, 6, 6, 6)
        self.lblValorBytes = QLabel(self.cajaBytes)
        self.lblValorBytes.setObjectName(u"lblValorBytes")
        self.lblValorBytes.setAlignment(Qt.AlignCenter)
        self.lblValorBytes.setProperty(u"clase", u"valorEstadistica")

        self.layoutCajaBytes.addWidget(self.lblValorBytes)

        self.lblNombreBytes = QLabel(self.cajaBytes)
        self.lblNombreBytes.setObjectName(u"lblNombreBytes")
        self.lblNombreBytes.setAlignment(Qt.AlignCenter)
        self.lblNombreBytes.setProperty(u"clase", u"nombreEstadistica")

        self.layoutCajaBytes.addWidget(self.lblNombreBytes)


        self.layoutCajasEstadisticas.addWidget(self.cajaBytes, 0, 1, 1, 1)

        self.cajaRitmo = QFrame(self.contenidoDesplazableEstadisticas)
        self.cajaRitmo.setObjectName(u"cajaRitmo")
        self.cajaRitmo.setProperty(u"clase", u"cajaEstadistica")
        self.layoutCajaRitmo = QVBoxLayout(self.cajaRitmo)
        self.layoutCajaRitmo.setSpacing(0)
        self.layoutCajaRitmo.setObjectName(u"layoutCajaRitmo")
        self.layoutCajaRitmo.setContentsMargins(6, 6, 6, 6)
        self.lblValorRitmo = QLabel(self.cajaRitmo)
        self.lblValorRitmo.setObjectName(u"lblValorRitmo")
        self.lblValorRitmo.setAlignment(Qt.AlignCenter)
        self.lblValorRitmo.setProperty(u"clase", u"valorEstadistica")

        self.layoutCajaRitmo.addWidget(self.lblValorRitmo)

        self.lblNombreRitmo = QLabel(self.cajaRitmo)
        self.lblNombreRitmo.setObjectName(u"lblNombreRitmo")
        self.lblNombreRitmo.setAlignment(Qt.AlignCenter)
        self.lblNombreRitmo.setProperty(u"clase", u"nombreEstadistica")

        self.layoutCajaRitmo.addWidget(self.lblNombreRitmo)


        self.layoutCajasEstadisticas.addWidget(self.cajaRitmo, 1, 0, 1, 1)

        self.cajaDuracion = QFrame(self.contenidoDesplazableEstadisticas)
        self.cajaDuracion.setObjectName(u"cajaDuracion")
        self.cajaDuracion.setProperty(u"clase", u"cajaEstadistica")
        self.layoutCajaDuracion = QVBoxLayout(self.cajaDuracion)
        self.layoutCajaDuracion.setSpacing(0)
        self.layoutCajaDuracion.setObjectName(u"layoutCajaDuracion")
        self.layoutCajaDuracion.setContentsMargins(6, 6, 6, 6)
        self.lblValorDuracion = QLabel(self.cajaDuracion)
        self.lblValorDuracion.setObjectName(u"lblValorDuracion")
        self.lblValorDuracion.setAlignment(Qt.AlignCenter)
        self.lblValorDuracion.setProperty(u"clase", u"valorEstadistica")

        self.layoutCajaDuracion.addWidget(self.lblValorDuracion)

        self.lblNombreDuracion = QLabel(self.cajaDuracion)
        self.lblNombreDuracion.setObjectName(u"lblNombreDuracion")
        self.lblNombreDuracion.setAlignment(Qt.AlignCenter)
        self.lblNombreDuracion.setProperty(u"clase", u"nombreEstadistica")

        self.layoutCajaDuracion.addWidget(self.lblNombreDuracion)


        self.layoutCajasEstadisticas.addWidget(self.cajaDuracion, 1, 1, 1, 1)


        self.layoutContenidoDesplazable.addLayout(self.layoutCajasEstadisticas)

        self.lblSubtituloProtocolos = QLabel(self.contenidoDesplazableEstadisticas)
        self.lblSubtituloProtocolos.setObjectName(u"lblSubtituloProtocolos")
        self.lblSubtituloProtocolos.setProperty(u"clase", u"subtitulo")

        self.layoutContenidoDesplazable.addWidget(self.lblSubtituloProtocolos)

        self.contenedorProtocolos = QWidget(self.contenidoDesplazableEstadisticas)
        self.contenedorProtocolos.setObjectName(u"contenedorProtocolos")
        self.contenedorProtocolos.setMinimumSize(QSize(0, 30))
        self.contenedorProtocolos.setProperty(u"colorTCP", u"#8E7FE0")
        self.contenedorProtocolos.setProperty(u"colorUDP", u"#3CB4D6")
        self.contenedorProtocolos.setProperty(u"colorICMP", u"#B48CF0")
        self.contenedorProtocolos.setProperty(u"colorDNS", u"#2EAA6E")
        self.contenedorProtocolos.setProperty(u"colorHTTP", u"#E0A800")
        self.contenedorProtocolos.setProperty(u"colorHTTPS", u"#F10291")
        self.contenedorProtocolos.setProperty(u"colorARP", u"#F08A4B")
        self.contenedorProtocolos.setProperty(u"colorIPv6", u"#9C8792")
        self.contenedorProtocolos.setProperty(u"colorOtro", u"#C9B4C0")
        self.layoutContenedorProtocolos = QVBoxLayout(self.contenedorProtocolos)
        self.layoutContenedorProtocolos.setSpacing(0)
        self.layoutContenedorProtocolos.setObjectName(u"layoutContenedorProtocolos")
        self.layoutContenedorProtocolos.setContentsMargins(0, 0, 0, 0)

        self.layoutContenidoDesplazable.addWidget(self.contenedorProtocolos)

        self.lblSubtituloActividad = QLabel(self.contenidoDesplazableEstadisticas)
        self.lblSubtituloActividad.setObjectName(u"lblSubtituloActividad")
        self.lblSubtituloActividad.setProperty(u"clase", u"subtitulo")

        self.layoutContenidoDesplazable.addWidget(self.lblSubtituloActividad)

        self.contenedorActividad = QWidget(self.contenidoDesplazableEstadisticas)
        self.contenedorActividad.setObjectName(u"contenedorActividad")
        self.contenedorActividad.setMinimumSize(QSize(0, 60))
        self.layoutContenedorActividad = QVBoxLayout(self.contenedorActividad)
        self.layoutContenedorActividad.setSpacing(0)
        self.layoutContenedorActividad.setObjectName(u"layoutContenedorActividad")
        self.layoutContenedorActividad.setContentsMargins(0, 0, 0, 0)

        self.layoutContenidoDesplazable.addWidget(self.contenedorActividad)

        self.espaciadorEstadisticas = QSpacerItem(10, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutContenidoDesplazable.addItem(self.espaciadorEstadisticas)

        self.desplazamientoEstadisticas.setWidget(self.contenidoDesplazableEstadisticas)

        self.layoutContenidoEstadisticas.addWidget(self.desplazamientoEstadisticas)


        self.layoutPanelEstadisticas.addWidget(self.contenidoEstadisticas)


        self.layoutPaginaEstadisticas.addWidget(self.panelEstadisticas)

        self.pilaPaneles.addWidget(self.paginaEstadisticas)

        self.layoutCentral.addWidget(self.pilaPaneles)

        VentanaPrincipal.setCentralWidget(self.centralwidget)
        self.barraMenu = QMenuBar(VentanaPrincipal)
        self.barraMenu.setObjectName(u"barraMenu")
        self.barraMenu.setGeometry(QRect(0, 0, 1400, 30))
        self.menuArchivo = QMenu(self.barraMenu)
        self.menuArchivo.setObjectName(u"menuArchivo")
        self.menuCaptura = QMenu(self.barraMenu)
        self.menuCaptura.setObjectName(u"menuCaptura")
        self.menuVer = QMenu(self.barraMenu)
        self.menuVer.setObjectName(u"menuVer")
        self.menuAyuda = QMenu(self.barraMenu)
        self.menuAyuda.setObjectName(u"menuAyuda")
        VentanaPrincipal.setMenuBar(self.barraMenu)

        self.barraMenu.addAction(self.menuArchivo.menuAction())
        self.barraMenu.addAction(self.menuCaptura.menuAction())
        self.barraMenu.addAction(self.menuVer.menuAction())
        self.barraMenu.addAction(self.menuAyuda.menuAction())
        self.menuArchivo.addAction(self.actionElegirRed)
        self.menuArchivo.addAction(self.actionGuardarPcap)
        self.menuArchivo.addSeparator()
        self.menuArchivo.addAction(self.actionSalir)
        self.menuCaptura.addAction(self.actionIniciar)
        self.menuCaptura.addAction(self.actionDetener)
        self.menuCaptura.addAction(self.actionLimpiar)
        self.menuVer.addAction(self.actionOrdenarVentanas)
        self.menuVer.addSeparator()
        self.menuAyuda.addAction(self.actionGuiaRapida)
        self.menuAyuda.addAction(self.actionDiagnostico)
        self.menuAyuda.addSeparator()
        self.menuAyuda.addAction(self.actionAcercaDe)

        self.retranslateUi(VentanaPrincipal)

        QMetaObject.connectSlotsByName(VentanaPrincipal)
    # setupUi

    def retranslateUi(self, VentanaPrincipal):
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"Analizador de tr\u00e1fico de red Sniffer", None))
        self.actionElegirRed.setText(QCoreApplication.translate("VentanaPrincipal", u"Elegir red\u2026", None))
#if QT_CONFIG(tooltip)
        self.actionElegirRed.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Elegir la red a analizar", None))
#endif // QT_CONFIG(tooltip)
        self.actionGuardarPcap.setText(QCoreApplication.translate("VentanaPrincipal", u"Guardar PCAP\u2026", None))
        self.actionSalir.setText(QCoreApplication.translate("VentanaPrincipal", u"Salir", None))
        self.actionIniciar.setText(QCoreApplication.translate("VentanaPrincipal", u"Iniciar captura", None))
        self.actionDetener.setText(QCoreApplication.translate("VentanaPrincipal", u"Detener captura", None))
        self.actionLimpiar.setText(QCoreApplication.translate("VentanaPrincipal", u"Limpiar", None))
        self.actionOrdenarVentanas.setText(QCoreApplication.translate("VentanaPrincipal", u"Ordenar ventanas", None))
#if QT_CONFIG(tooltip)
        self.actionOrdenarVentanas.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Volver a acomodar todos los paneles", None))
#endif // QT_CONFIG(tooltip)
        self.actionGuiaRapida.setText(QCoreApplication.translate("VentanaPrincipal", u"Gu\u00eda r\u00e1pida", None))
        self.actionDiagnostico.setText(QCoreApplication.translate("VentanaPrincipal", u"Diagn\u00f3stico (Scapy y Npcap)", None))
        self.actionAcercaDe.setText(QCoreApplication.translate("VentanaPrincipal", u"Acerca de", None))
        self.lblTituloApp.setText(QCoreApplication.translate("VentanaPrincipal", u"ANALIZADOR DE TR\u00c1FICO DE RED <span style=\"color:#F10291;\">SNIFFER</span>", None))
        self.lblSubtituloApp.setText(QCoreApplication.translate("VentanaPrincipal", u"captura \u00b7 filtra \u00b7 analiza  \u2014  Python + Scapy", None))
        self.lblRedActual.setText(QCoreApplication.translate("VentanaPrincipal", u"Sin red elegida", None))
#if QT_CONFIG(tooltip)
        self.lblRedActual.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Red que se est\u00e1 analizando", None))
#endif // QT_CONFIG(tooltip)
        self.btnInicio.setText(QCoreApplication.translate("VentanaPrincipal", u"Paneles", None))
#if QT_CONFIG(tooltip)
        self.btnInicio.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Abrir, cerrar u ordenar los paneles", None))
#endif // QT_CONFIG(tooltip)
        self.lblMensaje.setText("")
        self.lblMemoria.setText("")
#if QT_CONFIG(tooltip)
        self.pilaPaneles.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Paneles del escritorio: en ejecuci\u00f3n, Python los convierte en ventanas movibles", None))
#endif // QT_CONFIG(tooltip)
        self.panelConfiguracion.setProperty(u"nombreCorto", QCoreApplication.translate("VentanaPrincipal", u"Captura", None))
        self.lblTituloConfiguracion.setText(QCoreApplication.translate("VentanaPrincipal", u"1. Configuraci\u00f3n de captura", None))
#if QT_CONFIG(tooltip)
        self.btnMinimizarConfiguracion.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Minimizar a la barra de tareas", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnMaximizarConfiguracion.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Maximizar / restaurar", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnCerrarConfiguracion.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        self.lblTituloInterfaz.setText(QCoreApplication.translate("VentanaPrincipal", u"Interfaz de red", None))
#if QT_CONFIG(tooltip)
        self.cmbInterfaz.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Tarjeta de red en la que se realizar\u00e1 la captura", None))
#endif // QT_CONFIG(tooltip)
        self.btnElegirRed.setText(QCoreApplication.translate("VentanaPrincipal", u"Elegir red", None))
#if QT_CONFIG(tooltip)
        self.btnElegirRed.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Ver todas las redes con su tr\u00e1fico en vivo y elegir una", None))
#endif // QT_CONFIG(tooltip)
        self.btnActualizarInterfaces.setText(QCoreApplication.translate("VentanaPrincipal", u"Actualizar", None))
#if QT_CONFIG(tooltip)
        self.btnActualizarInterfaces.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Volver a detectar las interfaces de red", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.lblIconoEstado.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Indicador de estado del sniffer", None))
#endif // QT_CONFIG(tooltip)
        self.lblEstado.setText(QCoreApplication.translate("VentanaPrincipal", u"Detenido", None))
#if QT_CONFIG(tooltip)
        self.lblEstado.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Indicador de estado del sniffer", None))
#endif // QT_CONFIG(tooltip)
        self.lblContador.setText(QCoreApplication.translate("VentanaPrincipal", u"Paquetes: 0", None))
#if QT_CONFIG(tooltip)
        self.lblContador.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Total de paquetes capturados", None))
#endif // QT_CONFIG(tooltip)
        self.lblTituloFiltro.setText(QCoreApplication.translate("VentanaPrincipal", u"Filtro BPF", None))
#if QT_CONFIG(tooltip)
        self.cmbFiltroPredefinido.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Filtros predefinidos (puedes editarlos en el campo de la derecha)", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.txtFiltro.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Expresi\u00f3n BPF que se aplica DURANTE la captura (par\u00e1metro filter= de sniff)", None))
#endif // QT_CONFIG(tooltip)
        self.txtFiltro.setPlaceholderText(QCoreApplication.translate("VentanaPrincipal", u"Vac\u00edo = capturar todo.  Ej.: tcp port 443 \u00b7 udp port 53 \u00b7 icmp \u00b7 host 192.168.1.10", None))
        self.btnValidarFiltro.setText(QCoreApplication.translate("VentanaPrincipal", u"Validar", None))
#if QT_CONFIG(tooltip)
        self.btnValidarFiltro.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Comprobar la sintaxis del filtro BPF sin iniciar la captura", None))
#endif // QT_CONFIG(tooltip)
        self.chkPromiscuo.setText(QCoreApplication.translate("VentanaPrincipal", u"Modo promiscuo", None))
#if QT_CONFIG(tooltip)
        self.chkPromiscuo.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Modo promiscuo: la tarjeta tambi\u00e9n acepta tramas dirigidas a otros equipos.\n"
"Sirve para demostrar la pregunta 2 de la defensa (captura normal vs. promiscua).", None))
#endif // QT_CONFIG(tooltip)
        self.btnIniciar.setText(QCoreApplication.translate("VentanaPrincipal", u"Iniciar", None))
#if QT_CONFIG(tooltip)
        self.btnIniciar.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Comenzar la captura (F5)", None))
#endif // QT_CONFIG(tooltip)
        self.btnDetener.setText(QCoreApplication.translate("VentanaPrincipal", u"Detener", None))
#if QT_CONFIG(tooltip)
        self.btnDetener.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Finalizar la captura (F6)", None))
#endif // QT_CONFIG(tooltip)
        self.btnLimpiar.setText(QCoreApplication.translate("VentanaPrincipal", u"Limpiar", None))
#if QT_CONFIG(tooltip)
        self.btnLimpiar.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Borrar la tabla y los paquetes en memoria", None))
#endif // QT_CONFIG(tooltip)
        self.btnGuardarPcap.setText(QCoreApplication.translate("VentanaPrincipal", u"Guardar PCAP", None))
#if QT_CONFIG(tooltip)
        self.btnGuardarPcap.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Almacenar los paquetes en un archivo .pcap (Ctrl+S)", None))
#endif // QT_CONFIG(tooltip)
        self.lblTituloLimite.setText(QCoreApplication.translate("VentanaPrincipal", u"M\u00e1x. paquetes en memoria", None))
#if QT_CONFIG(tooltip)
        self.spnLimiteMemoria.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Solo se conservan los \u00faltimos N paquetes para mostrarlos y exportarlos a PCAP", None))
#endif // QT_CONFIG(tooltip)
        self.chkAutoDesplazar.setText(QCoreApplication.translate("VentanaPrincipal", u"Seguir al \u00faltimo paquete", None))
        self.panelPaquetes.setProperty(u"nombreCorto", QCoreApplication.translate("VentanaPrincipal", u"Paquetes", None))
        self.lblTituloPaquetes.setText(QCoreApplication.translate("VentanaPrincipal", u"2. Listado de paquetes", None))
#if QT_CONFIG(tooltip)
        self.btnMinimizarPaquetes.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Minimizar a la barra de tareas", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnMaximizarPaquetes.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Maximizar / restaurar", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnCerrarPaquetes.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        self.panelDetalles.setProperty(u"nombreCorto", QCoreApplication.translate("VentanaPrincipal", u"Capas", None))
        self.lblTituloDetalles.setText(QCoreApplication.translate("VentanaPrincipal", u"3. Detalle por capas", None))
#if QT_CONFIG(tooltip)
        self.btnMinimizarDetalles.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Minimizar a la barra de tareas", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnMaximizarDetalles.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Maximizar / restaurar", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnCerrarDetalles.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        ___qtreewidgetitem = self.arbolDetalles.headerItem()
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("VentanaPrincipal", u"Valor", None))
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("VentanaPrincipal", u"Campo", None))
        self.panelPayload.setProperty(u"nombreCorto", QCoreApplication.translate("VentanaPrincipal", u"Carga \u00fatil", None))
        self.lblTituloPayload.setText(QCoreApplication.translate("VentanaPrincipal", u"4. Carga \u00fatil \u00b7 hex y ASCII", None))
#if QT_CONFIG(tooltip)
        self.btnMinimizarPayload.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Minimizar a la barra de tareas", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnMaximizarPayload.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Maximizar / restaurar", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnCerrarPayload.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        self.chkTramaCompleta.setText(QCoreApplication.translate("VentanaPrincipal", u"Mostrar la trama completa (encabezados + carga \u00fatil)", None))
#if QT_CONFIG(tooltip)
        self.chkTramaCompleta.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Desmarcado: solo la carga \u00fatil de la capa de aplicaci\u00f3n. Marcado: la trama completa", None))
#endif // QT_CONFIG(tooltip)
        self.txtPayload.setPlaceholderText(QCoreApplication.translate("VentanaPrincipal", u"Selecciona un paquete de la tabla para ver su carga \u00fatil.", None))
        self.panelEstadisticas.setProperty(u"nombreCorto", QCoreApplication.translate("VentanaPrincipal", u"Estad\u00edsticas", None))
        self.lblTituloEstadisticas.setText(QCoreApplication.translate("VentanaPrincipal", u"5. Estad\u00edsticas", None))
#if QT_CONFIG(tooltip)
        self.btnMinimizarEstadisticas.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Minimizar a la barra de tareas", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnMaximizarEstadisticas.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Maximizar / restaurar", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.btnCerrarEstadisticas.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        self.lblValorTotal.setText(QCoreApplication.translate("VentanaPrincipal", u"0", None))
        self.lblNombreTotal.setText(QCoreApplication.translate("VentanaPrincipal", u"paquetes", None))
        self.lblValorBytes.setText(QCoreApplication.translate("VentanaPrincipal", u"0 B", None))
        self.lblNombreBytes.setText(QCoreApplication.translate("VentanaPrincipal", u"datos", None))
        self.lblValorRitmo.setText(QCoreApplication.translate("VentanaPrincipal", u"0", None))
        self.lblNombreRitmo.setText(QCoreApplication.translate("VentanaPrincipal", u"paquetes/s", None))
        self.lblValorDuracion.setText(QCoreApplication.translate("VentanaPrincipal", u"00:00", None))
        self.lblNombreDuracion.setText(QCoreApplication.translate("VentanaPrincipal", u"duraci\u00f3n", None))
        self.lblSubtituloProtocolos.setText(QCoreApplication.translate("VentanaPrincipal", u"Protocolos", None))
        self.lblSubtituloActividad.setText(QCoreApplication.translate("VentanaPrincipal", u"Actividad (paquetes por segundo)", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("VentanaPrincipal", u"&Archivo", None))
        self.menuCaptura.setTitle(QCoreApplication.translate("VentanaPrincipal", u"&Captura", None))
        self.menuVer.setTitle(QCoreApplication.translate("VentanaPrincipal", u"&Ver", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("VentanaPrincipal", u"Ay&uda", None))
    # retranslateUi

