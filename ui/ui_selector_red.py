# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'selector_red.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QFrame, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QToolButton,
    QVBoxLayout, QWidget)
from . import recursos_rc

class Ui_SelectorRed(object):
    def setupUi(self, SelectorRed):
        if not SelectorRed.objectName():
            SelectorRed.setObjectName(u"SelectorRed")
        SelectorRed.resize(960, 600)
        icon = QIcon()
        icon.addFile(u":/iconos/computadora.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        SelectorRed.setWindowIcon(icon)
        SelectorRed.setStyleSheet(u"/* =====================================================================\n"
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
"QDialog#SelectorRed {\n"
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
" "
                        "   font-family: \"DotGothic16\";\n"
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
"QComboBox,"
                        " QLineEdit, QSpinBox {\n"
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
"QComboBox::down-arrow:disabled, QSpinBox::up-arrow:disabled, QSpinBox::down-arrow:disa"
                        "bled {\n"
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
        self.layoutSelector = QVBoxLayout(SelectorRed)
        self.layoutSelector.setObjectName(u"layoutSelector")
        self.layoutSelector.setContentsMargins(10, 10, 10, 10)
        self.panelSelector = QFrame(SelectorRed)
        self.panelSelector.setObjectName(u"panelSelector")
        self.panelSelector.setProperty(u"clase", u"ventana")
        self.panelSelector.setProperty(u"activa", u"true")
        self.layoutPanelSelector = QVBoxLayout(self.panelSelector)
        self.layoutPanelSelector.setSpacing(0)
        self.layoutPanelSelector.setObjectName(u"layoutPanelSelector")
        self.layoutPanelSelector.setContentsMargins(0, 0, 0, 0)
        self.barraSelector = QWidget(self.panelSelector)
        self.barraSelector.setObjectName(u"barraSelector")
        self.barraSelector.setProperty(u"clase", u"barraTitulo")
        self.barraSelector.setProperty(u"activa", u"true")
        self.barraSelector.setCursor(QCursor(Qt.CursorShape.SizeAllCursor))
        self.layoutBarraSelector = QHBoxLayout(self.barraSelector)
        self.layoutBarraSelector.setSpacing(6)
        self.layoutBarraSelector.setObjectName(u"layoutBarraSelector")
        self.layoutBarraSelector.setContentsMargins(8, 3, 6, 3)
        self.lblIconoSelector = QLabel(self.barraSelector)
        self.lblIconoSelector.setObjectName(u"lblIconoSelector")
        self.lblIconoSelector.setPixmap(QPixmap(u":/iconos/red_inalambrica.png"))

        self.layoutBarraSelector.addWidget(self.lblIconoSelector)

        self.lblTituloSelector = QLabel(self.barraSelector)
        self.lblTituloSelector.setObjectName(u"lblTituloSelector")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lblTituloSelector.sizePolicy().hasHeightForWidth())
        self.lblTituloSelector.setSizePolicy(sizePolicy)
        self.lblTituloSelector.setProperty(u"clase", u"tituloVentana")

        self.layoutBarraSelector.addWidget(self.lblTituloSelector)

        self.espaciadorBarraSelector = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBarraSelector.addItem(self.espaciadorBarraSelector)

        self.btnCerrarSelector = QToolButton(self.barraSelector)
        self.btnCerrarSelector.setObjectName(u"btnCerrarSelector")
        icon1 = QIcon()
        icon1.addFile(u":/iconos/boton_cerrar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnCerrarSelector.setIcon(icon1)
        self.btnCerrarSelector.setIconSize(QSize(18, 18))
        self.btnCerrarSelector.setAutoRaise(True)
        self.btnCerrarSelector.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnCerrarSelector.setProperty(u"clase", u"botonTitulo")

        self.layoutBarraSelector.addWidget(self.btnCerrarSelector)


        self.layoutPanelSelector.addWidget(self.barraSelector)

        self.contenidoSelector = QWidget(self.panelSelector)
        self.contenidoSelector.setObjectName(u"contenidoSelector")
        self.contenidoSelector.setProperty(u"clase", u"contenido")
        self.layoutContenidoSelector = QVBoxLayout(self.contenidoSelector)
        self.layoutContenidoSelector.setSpacing(8)
        self.layoutContenidoSelector.setObjectName(u"layoutContenidoSelector")
        self.layoutContenidoSelector.setContentsMargins(16, 12, 16, 14)
        self.layoutCuerpoSelector = QHBoxLayout()
        self.layoutCuerpoSelector.setSpacing(16)
        self.layoutCuerpoSelector.setObjectName(u"layoutCuerpoSelector")
        self.layoutColumnaTarjetas = QVBoxLayout()
        self.layoutColumnaTarjetas.setSpacing(8)
        self.layoutColumnaTarjetas.setObjectName(u"layoutColumnaTarjetas")
        self.lblPregunta = QLabel(self.contenidoSelector)
        self.lblPregunta.setObjectName(u"lblPregunta")

        self.layoutColumnaTarjetas.addWidget(self.lblPregunta)

        self.lblAyudaSelector = QLabel(self.contenidoSelector)
        self.lblAyudaSelector.setObjectName(u"lblAyudaSelector")
        self.lblAyudaSelector.setWordWrap(True)

        self.layoutColumnaTarjetas.addWidget(self.lblAyudaSelector)

        self.areaTarjetas = QScrollArea(self.contenidoSelector)
        self.areaTarjetas.setObjectName(u"areaTarjetas")
        self.areaTarjetas.setWidgetResizable(True)
        self.areaTarjetas.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.contenedorTarjetas = QWidget()
        self.contenedorTarjetas.setObjectName(u"contenedorTarjetas")
        self.contenedorTarjetas.setGeometry(QRect(0, 0, 480, 380))
        self.layoutTarjetas = QVBoxLayout(self.contenedorTarjetas)
        self.layoutTarjetas.setSpacing(10)
        self.layoutTarjetas.setObjectName(u"layoutTarjetas")
        self.layoutTarjetas.setContentsMargins(2, 2, 8, 2)
        self.espaciadorTarjetas = QSpacerItem(10, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutTarjetas.addItem(self.espaciadorTarjetas)

        self.areaTarjetas.setWidget(self.contenedorTarjetas)

        self.layoutColumnaTarjetas.addWidget(self.areaTarjetas)


        self.layoutCuerpoSelector.addLayout(self.layoutColumnaTarjetas)

        self.panelInfoRed = QFrame(self.contenidoSelector)
        self.panelInfoRed.setObjectName(u"panelInfoRed")
        self.panelInfoRed.setProperty(u"clase", u"panelInfo")
        self.panelInfoRed.setMinimumSize(QSize(340, 0))
        self.layoutPanelInfo = QVBoxLayout(self.panelInfoRed)
        self.layoutPanelInfo.setSpacing(8)
        self.layoutPanelInfo.setObjectName(u"layoutPanelInfo")
        self.layoutPanelInfo.setContentsMargins(14, 12, 14, 12)
        self.layoutInfoTitulo = QHBoxLayout()
        self.layoutInfoTitulo.setSpacing(10)
        self.layoutInfoTitulo.setObjectName(u"layoutInfoTitulo")
        self.lblInfoIcono = QLabel(self.panelInfoRed)
        self.lblInfoIcono.setObjectName(u"lblInfoIcono")
        self.lblInfoIcono.setPixmap(QPixmap(u":/iconos/red_inalambrica@2x.png"))

        self.layoutInfoTitulo.addWidget(self.lblInfoIcono)

        self.layoutInfoNombres = QVBoxLayout()
        self.layoutInfoNombres.setSpacing(2)
        self.layoutInfoNombres.setObjectName(u"layoutInfoNombres")
        self.lblInfoNombre = QLabel(self.panelInfoRed)
        self.lblInfoNombre.setObjectName(u"lblInfoNombre")
        self.lblInfoNombre.setWordWrap(True)

        self.layoutInfoNombres.addWidget(self.lblInfoNombre)

        self.lblInfoDescripcion = QLabel(self.panelInfoRed)
        self.lblInfoDescripcion.setObjectName(u"lblInfoDescripcion")
        self.lblInfoDescripcion.setWordWrap(True)

        self.layoutInfoNombres.addWidget(self.lblInfoDescripcion)


        self.layoutInfoTitulo.addLayout(self.layoutInfoNombres)


        self.layoutPanelInfo.addLayout(self.layoutInfoTitulo)

        self.formularioInfo = QFormLayout()
        self.formularioInfo.setObjectName(u"formularioInfo")
        self.formularioInfo.setHorizontalSpacing(14)
        self.formularioInfo.setVerticalSpacing(6)
        self.lblEtiquetaTipo = QLabel(self.panelInfoRed)
        self.lblEtiquetaTipo.setObjectName(u"lblEtiquetaTipo")
        self.lblEtiquetaTipo.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaTipo)

        self.lblInfoTipo = QLabel(self.panelInfoRed)
        self.lblInfoTipo.setObjectName(u"lblInfoTipo")
        self.lblInfoTipo.setProperty(u"clase", u"dato")
        self.lblInfoTipo.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lblInfoTipo)

        self.lblEtiquetaIp = QLabel(self.panelInfoRed)
        self.lblEtiquetaIp.setObjectName(u"lblEtiquetaIp")
        self.lblEtiquetaIp.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaIp)

        self.lblInfoIp = QLabel(self.panelInfoRed)
        self.lblInfoIp.setObjectName(u"lblInfoIp")
        self.lblInfoIp.setProperty(u"clase", u"dato")
        self.lblInfoIp.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lblInfoIp)

        self.lblEtiquetaMac = QLabel(self.panelInfoRed)
        self.lblEtiquetaMac.setObjectName(u"lblEtiquetaMac")
        self.lblEtiquetaMac.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaMac)

        self.lblInfoMac = QLabel(self.panelInfoRed)
        self.lblInfoMac.setObjectName(u"lblInfoMac")
        self.lblInfoMac.setProperty(u"clase", u"dato")
        self.lblInfoMac.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lblInfoMac)

        self.lblEtiquetaRecibido = QLabel(self.panelInfoRed)
        self.lblEtiquetaRecibido.setObjectName(u"lblEtiquetaRecibido")
        self.lblEtiquetaRecibido.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaRecibido)

        self.lblInfoRecibido = QLabel(self.panelInfoRed)
        self.lblInfoRecibido.setObjectName(u"lblInfoRecibido")
        self.lblInfoRecibido.setProperty(u"clase", u"dato")
        self.lblInfoRecibido.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lblInfoRecibido)

        self.lblEtiquetaEnviado = QLabel(self.panelInfoRed)
        self.lblEtiquetaEnviado.setObjectName(u"lblEtiquetaEnviado")
        self.lblEtiquetaEnviado.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(4, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaEnviado)

        self.lblInfoEnviado = QLabel(self.panelInfoRed)
        self.lblInfoEnviado.setObjectName(u"lblInfoEnviado")
        self.lblInfoEnviado.setProperty(u"clase", u"dato")
        self.lblInfoEnviado.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lblInfoEnviado)

        self.lblEtiquetaRitmo = QLabel(self.panelInfoRed)
        self.lblEtiquetaRitmo.setObjectName(u"lblEtiquetaRitmo")
        self.lblEtiquetaRitmo.setProperty(u"clase", u"etiqueta")

        self.formularioInfo.setWidget(5, QFormLayout.ItemRole.LabelRole, self.lblEtiquetaRitmo)

        self.lblInfoRitmo = QLabel(self.panelInfoRed)
        self.lblInfoRitmo.setObjectName(u"lblInfoRitmo")
        self.lblInfoRitmo.setProperty(u"clase", u"dato")
        self.lblInfoRitmo.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formularioInfo.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lblInfoRitmo)


        self.layoutPanelInfo.addLayout(self.formularioInfo)

        self.contenedorGraficaInfo = QWidget(self.panelInfoRed)
        self.contenedorGraficaInfo.setObjectName(u"contenedorGraficaInfo")
        self.contenedorGraficaInfo.setMinimumSize(QSize(0, 60))
        self.contenedorGraficaInfo.setMaximumSize(QSize(16777215, 90))
        self.layoutContenedorGraficaInfo = QVBoxLayout(self.contenedorGraficaInfo)
        self.layoutContenedorGraficaInfo.setSpacing(0)
        self.layoutContenedorGraficaInfo.setObjectName(u"layoutContenedorGraficaInfo")
        self.layoutContenedorGraficaInfo.setContentsMargins(0, 0, 0, 0)

        self.layoutPanelInfo.addWidget(self.contenedorGraficaInfo)

        self.lblEtiquetaFiltroInicial = QLabel(self.panelInfoRed)
        self.lblEtiquetaFiltroInicial.setObjectName(u"lblEtiquetaFiltroInicial")
        self.lblEtiquetaFiltroInicial.setProperty(u"clase", u"etiqueta")

        self.layoutPanelInfo.addWidget(self.lblEtiquetaFiltroInicial)

        self.cmbFiltroInicial = QComboBox(self.panelInfoRed)
        self.cmbFiltroInicial.setObjectName(u"cmbFiltroInicial")

        self.layoutPanelInfo.addWidget(self.cmbFiltroInicial)

        self.espaciadorInfo = QSpacerItem(10, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutPanelInfo.addItem(self.espaciadorInfo)

        self.layoutBotonesSelector = QHBoxLayout()
        self.layoutBotonesSelector.setSpacing(8)
        self.layoutBotonesSelector.setObjectName(u"layoutBotonesSelector")
        self.btnSoloAbrir = QPushButton(self.panelInfoRed)
        self.btnSoloAbrir.setObjectName(u"btnSoloAbrir")
        icon2 = QIcon()
        icon2.addFile(u":/iconos/panel_paquetes.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnSoloAbrir.setIcon(icon2)
        self.btnSoloAbrir.setIconSize(QSize(24, 24))
        self.btnSoloAbrir.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutBotonesSelector.addWidget(self.btnSoloAbrir)

        self.btnAnalizar = QPushButton(self.panelInfoRed)
        self.btnAnalizar.setObjectName(u"btnAnalizar")
        icon3 = QIcon()
        icon3.addFile(u":/iconos/iniciar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btnAnalizar.setIcon(icon3)
        self.btnAnalizar.setIconSize(QSize(24, 24))
        self.btnAnalizar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layoutBotonesSelector.addWidget(self.btnAnalizar)


        self.layoutPanelInfo.addLayout(self.layoutBotonesSelector)


        self.layoutCuerpoSelector.addWidget(self.panelInfoRed)


        self.layoutContenidoSelector.addLayout(self.layoutCuerpoSelector)


        self.layoutPanelSelector.addWidget(self.contenidoSelector)


        self.layoutSelector.addWidget(self.panelSelector)


        self.retranslateUi(SelectorRed)

        QMetaObject.connectSlotsByName(SelectorRed)
    # setupUi

    def retranslateUi(self, SelectorRed):
        SelectorRed.setWindowTitle(QCoreApplication.translate("SelectorRed", u"Elige la red a analizar", None))
        self.panelSelector.setProperty(u"nombreCorto", QCoreApplication.translate("SelectorRed", u"redes disponibles", None))
        self.lblTituloSelector.setText(QCoreApplication.translate("SelectorRed", u"redes disponibles", None))
#if QT_CONFIG(tooltip)
        self.btnCerrarSelector.setToolTip(QCoreApplication.translate("SelectorRed", u"Cerrar (se reabre desde Ver o Paneles)", None))
#endif // QT_CONFIG(tooltip)
        self.lblPregunta.setText(QCoreApplication.translate("SelectorRed", u"\u00bfQu\u00e9 red quieres analizar?", None))
        self.lblAyudaSelector.setText(QCoreApplication.translate("SelectorRed", u"Toca una tarjeta para ver su informaci\u00f3n. Las barritas muestran el tr\u00e1fico en vivo: la red que m\u00e1s se mueve suele ser la que est\u00e1s usando. Doble clic para empezar.", None))
        self.lblInfoNombre.setText(QCoreApplication.translate("SelectorRed", u"Elige una red", None))
        self.lblInfoDescripcion.setText(QCoreApplication.translate("SelectorRed", u"Toca una tarjeta de la izquierda.", None))
        self.lblEtiquetaTipo.setText(QCoreApplication.translate("SelectorRed", u"Tipo", None))
        self.lblInfoTipo.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaIp.setText(QCoreApplication.translate("SelectorRed", u"Direcci\u00f3n IP", None))
        self.lblInfoIp.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaMac.setText(QCoreApplication.translate("SelectorRed", u"Direcci\u00f3n MAC", None))
        self.lblInfoMac.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaRecibido.setText(QCoreApplication.translate("SelectorRed", u"Recibido", None))
        self.lblInfoRecibido.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaEnviado.setText(QCoreApplication.translate("SelectorRed", u"Enviado", None))
        self.lblInfoEnviado.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaRitmo.setText(QCoreApplication.translate("SelectorRed", u"Actividad ahora", None))
        self.lblInfoRitmo.setText(QCoreApplication.translate("SelectorRed", u"\u2014", None))
        self.lblEtiquetaFiltroInicial.setText(QCoreApplication.translate("SelectorRed", u"\u00bfQu\u00e9 quieres ver? (filtro inicial)", None))
        self.btnSoloAbrir.setText(QCoreApplication.translate("SelectorRed", u"Solo abrir", None))
#if QT_CONFIG(tooltip)
        self.btnSoloAbrir.setToolTip(QCoreApplication.translate("SelectorRed", u"Elegir esta red sin empezar a capturar todav\u00eda", None))
#endif // QT_CONFIG(tooltip)
        self.btnAnalizar.setText(QCoreApplication.translate("SelectorRed", u"Analizar esta red", None))
#if QT_CONFIG(tooltip)
        self.btnAnalizar.setToolTip(QCoreApplication.translate("SelectorRed", u"Elegir esta red y comenzar la captura (tambi\u00e9n: doble clic en la tarjeta)", None))
#endif // QT_CONFIG(tooltip)
    # retranslateUi

