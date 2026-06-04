# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.3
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
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenuBar, QPlainTextEdit,
    QPushButton, QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.one = QPushButton(self.centralwidget)
        self.one.setObjectName(u"one")
        self.one.setGeometry(QRect(110, 130, 100, 32))
        self.two = QPushButton(self.centralwidget)
        self.two.setObjectName(u"two")
        self.two.setGeometry(QRect(260, 130, 100, 32))
        self.three = QPushButton(self.centralwidget)
        self.three.setObjectName(u"three")
        self.three.setGeometry(QRect(410, 130, 100, 32))
        self.four = QPushButton(self.centralwidget)
        self.four.setObjectName(u"four")
        self.four.setGeometry(QRect(110, 200, 100, 32))
        self.five = QPushButton(self.centralwidget)
        self.five.setObjectName(u"five")
        self.five.setGeometry(QRect(260, 200, 100, 32))
        self.six = QPushButton(self.centralwidget)
        self.six.setObjectName(u"six")
        self.six.setGeometry(QRect(420, 200, 100, 32))
        self.seven = QPushButton(self.centralwidget)
        self.seven.setObjectName(u"seven")
        self.seven.setGeometry(QRect(110, 270, 100, 32))
        self.eight = QPushButton(self.centralwidget)
        self.eight.setObjectName(u"eight")
        self.eight.setGeometry(QRect(260, 270, 100, 32))
        self.nine = QPushButton(self.centralwidget)
        self.nine.setObjectName(u"nine")
        self.nine.setGeometry(QRect(420, 270, 100, 32))
        self.dot = QPushButton(self.centralwidget)
        self.dot.setObjectName(u"dot")
        self.dot.setGeometry(QRect(260, 330, 100, 32))
        self.zero = QPushButton(self.centralwidget)
        self.zero.setObjectName(u"zero")
        self.zero.setGeometry(QRect(110, 330, 100, 32))
        self.add = QPushButton(self.centralwidget)
        self.add.setObjectName(u"add")
        self.add.setGeometry(QRect(420, 330, 100, 32))
        self.sub = QPushButton(self.centralwidget)
        self.sub.setObjectName(u"sub")
        self.sub.setGeometry(QRect(110, 380, 100, 32))
        self.mul = QPushButton(self.centralwidget)
        self.mul.setObjectName(u"mul")
        self.mul.setGeometry(QRect(250, 380, 100, 32))
        self.div = QPushButton(self.centralwidget)
        self.div.setObjectName(u"div")
        self.div.setGeometry(QRect(430, 380, 100, 32))
        self.clear = QPushButton(self.centralwidget)
        self.clear.setObjectName(u"clear")
        self.clear.setGeometry(QRect(250, 430, 100, 32))
        self.equal = QPushButton(self.centralwidget)
        self.equal.setObjectName(u"equal")
        self.equal.setGeometry(QRect(430, 420, 100, 32))
        self.display = QPlainTextEdit(self.centralwidget)
        self.display.setObjectName(u"display")
        self.display.setGeometry(QRect(110, 20, 541, 74))
        self.openbr = QPushButton(self.centralwidget)
        self.openbr.setObjectName(u"openbr")
        self.openbr.setGeometry(QRect(540, 130, 51, 32))
        self.closedbr = QPushButton(self.centralwidget)
        self.closedbr.setObjectName(u"closedbr")
        self.closedbr.setGeometry(QRect(600, 130, 61, 32))
        self.sqrt = QPushButton(self.centralwidget)
        self.sqrt.setObjectName(u"sqrt")
        self.sqrt.setGeometry(QRect(540, 200, 61, 32))
        self.square = QPushButton(self.centralwidget)
        self.square.setObjectName(u"square")
        self.square.setGeometry(QRect(610, 200, 71, 32))
        self.log = QPushButton(self.centralwidget)
        self.log.setObjectName(u"log")
        self.log.setGeometry(QRect(550, 271, 111, 31))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 30))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.one.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.two.setText(QCoreApplication.translate("MainWindow", u"2", None))
        self.three.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.four.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.five.setText(QCoreApplication.translate("MainWindow", u"5", None))
        self.six.setText(QCoreApplication.translate("MainWindow", u"6", None))
        self.seven.setText(QCoreApplication.translate("MainWindow", u"7", None))
        self.eight.setText(QCoreApplication.translate("MainWindow", u"8", None))
        self.nine.setText(QCoreApplication.translate("MainWindow", u"9", None))
        self.dot.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.zero.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.add.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.sub.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.mul.setText(QCoreApplication.translate("MainWindow", u"*", None))
        self.div.setText(QCoreApplication.translate("MainWindow", u"/", None))
        self.clear.setText(QCoreApplication.translate("MainWindow", u"clear", None))
        self.equal.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.openbr.setText(QCoreApplication.translate("MainWindow", u"(", None))
        self.closedbr.setText(QCoreApplication.translate("MainWindow", u")", None))
        self.sqrt.setText(QCoreApplication.translate("MainWindow", u"**0.5", None))
        self.square.setText(QCoreApplication.translate("MainWindow", u"**2", None))
        self.log.setText(QCoreApplication.translate("MainWindow", u"log10(", None))
    # retranslateUi

