# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tarjeta_red.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
from . import recursos_rc

class Ui_TarjetaRed(object):
    def setupUi(self, TarjetaRed):
        if not TarjetaRed.objectName():
            TarjetaRed.setObjectName(u"TarjetaRed")
        TarjetaRed.resize(470, 78)
        TarjetaRed.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(TarjetaRed.sizePolicy().hasHeightForWidth())
        TarjetaRed.setSizePolicy(sizePolicy)
        TarjetaRed.setProperty(u"clase", u"tarjeta")
        TarjetaRed.setProperty(u"seleccionada", u"false")
        self.layoutTarjeta = QHBoxLayout(TarjetaRed)
        self.layoutTarjeta.setSpacing(12)
        self.layoutTarjeta.setObjectName(u"layoutTarjeta")
        self.layoutTarjeta.setContentsMargins(10, 8, 10, 8)
        self.lblIconoTipo = QLabel(TarjetaRed)
        self.lblIconoTipo.setObjectName(u"lblIconoTipo")
        self.lblIconoTipo.setPixmap(QPixmap(u":/iconos/red_cable@2x.png"))
        self.lblIconoTipo.setMinimumSize(QSize(44, 44))
        self.lblIconoTipo.setAlignment(Qt.AlignCenter)

        self.layoutTarjeta.addWidget(self.lblIconoTipo)

        self.layoutTextosTarjeta = QVBoxLayout()
        self.layoutTextosTarjeta.setSpacing(2)
        self.layoutTextosTarjeta.setObjectName(u"layoutTextosTarjeta")
        self.layoutNombreTarjeta = QHBoxLayout()
        self.layoutNombreTarjeta.setSpacing(8)
        self.layoutNombreTarjeta.setObjectName(u"layoutNombreTarjeta")
        self.lblNombreRed = QLabel(TarjetaRed)
        self.lblNombreRed.setObjectName(u"lblNombreRed")

        self.layoutNombreTarjeta.addWidget(self.lblNombreRed)

        self.lblInsignia = QLabel(TarjetaRed)
        self.lblInsignia.setObjectName(u"lblInsignia")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.lblInsignia.sizePolicy().hasHeightForWidth())
        self.lblInsignia.setSizePolicy(sizePolicy1)
        self.lblInsignia.setProperty(u"clase", u"insignia")

        self.layoutNombreTarjeta.addWidget(self.lblInsignia)

        self.espaciadorNombreTarjeta = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutNombreTarjeta.addItem(self.espaciadorNombreTarjeta)


        self.layoutTextosTarjeta.addLayout(self.layoutNombreTarjeta)

        self.lblDetalleRed = QLabel(TarjetaRed)
        self.lblDetalleRed.setObjectName(u"lblDetalleRed")

        self.layoutTextosTarjeta.addWidget(self.lblDetalleRed)


        self.layoutTarjeta.addLayout(self.layoutTextosTarjeta)

        self.layoutActividadTarjeta = QVBoxLayout()
        self.layoutActividadTarjeta.setSpacing(2)
        self.layoutActividadTarjeta.setObjectName(u"layoutActividadTarjeta")
        self.contenedorGraficaTarjeta = QWidget(TarjetaRed)
        self.contenedorGraficaTarjeta.setObjectName(u"contenedorGraficaTarjeta")
        self.contenedorGraficaTarjeta.setMinimumSize(QSize(130, 34))
        self.contenedorGraficaTarjeta.setMaximumSize(QSize(16777215, 40))
        self.layoutContenedorGraficaTarjeta = QVBoxLayout(self.contenedorGraficaTarjeta)
        self.layoutContenedorGraficaTarjeta.setSpacing(0)
        self.layoutContenedorGraficaTarjeta.setObjectName(u"layoutContenedorGraficaTarjeta")
        self.layoutContenedorGraficaTarjeta.setContentsMargins(0, 0, 0, 0)

        self.layoutActividadTarjeta.addWidget(self.contenedorGraficaTarjeta)

        self.lblRitmo = QLabel(TarjetaRed)
        self.lblRitmo.setObjectName(u"lblRitmo")
        self.lblRitmo.setAlignment(Qt.AlignRight|Qt.AlignVCenter)

        self.layoutActividadTarjeta.addWidget(self.lblRitmo)


        self.layoutTarjeta.addLayout(self.layoutActividadTarjeta)


        self.retranslateUi(TarjetaRed)

        QMetaObject.connectSlotsByName(TarjetaRed)
    # setupUi

    def retranslateUi(self, TarjetaRed):
        self.lblNombreRed.setText(QCoreApplication.translate("TarjetaRed", u"Nombre de la red", None))
        self.lblInsignia.setText(QCoreApplication.translate("TarjetaRed", u"m\u00e1s activa", None))
        self.lblDetalleRed.setText(QCoreApplication.translate("TarjetaRed", u"IP \u00b7 MAC", None))
        self.lblRitmo.setText(QCoreApplication.translate("TarjetaRed", u"0 paq/s", None))
        pass
    # retranslateUi

