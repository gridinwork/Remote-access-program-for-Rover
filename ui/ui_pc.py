# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pc.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLCDNumber, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QSlider, QSpacerItem, QTabWidget,
    QTextBrowser, QVBoxLayout, QWidget)

from widgets.camera_widget import CameraWidget
import ui.pc_rc

class Ui_PillotControllApp(object):
    def setupUi(self, PillotControllApp):
        self.screen = QCoreApplication.instance().primaryScreen()
        if not PillotControllApp.objectName():
            PillotControllApp.setObjectName(u"PillotControllApp")
        PillotControllApp.resize(1246, 794)
        PillotControllApp.setMinimumSize(QSize(1024, 600))
        PillotControllApp.setMaximumSize(QSize(10240, 6000))
        self.centralwidget = QWidget(PillotControllApp)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(20)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(20)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.frame_4 = QFrame(self.centralwidget)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setMinimumSize(QSize(0, 0))
        font1 = QFont()
        font1.setPointSize(14)
        self.frame_4.setFont(font1)
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_4)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_5 = QLabel(self.frame_4)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(70, 0))
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_5)

        self.combo_pixhawk = QComboBox(self.frame_4)
        self.combo_pixhawk.addItem("")
        self.combo_pixhawk.addItem("")
        self.combo_pixhawk.setObjectName(u"combo_pixhawk")
        self.combo_pixhawk.setMinimumSize(QSize(140, 0))

        self.horizontalLayout_4.addWidget(self.combo_pixhawk)


        self.horizontalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_6 = QLabel(self.frame_4)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(70, 0))
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_6)

        self.combo_mega = QComboBox(self.frame_4)
        self.combo_mega.addItem("")
        self.combo_mega.addItem("")
        self.combo_mega.setObjectName(u"combo_mega")
        self.combo_mega.setMinimumSize(QSize(140, 0))

        self.horizontalLayout_5.addWidget(self.combo_mega)


        self.horizontalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.btn_connect = QPushButton(self.frame_4)
        self.btn_connect.setObjectName(u"btn_connect")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.btn_connect.sizePolicy().hasHeightForWidth())
        self.btn_connect.setSizePolicy(sizePolicy)
        self.btn_connect.setMinimumSize(QSize(100, 45))
        self.btn_connect.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout.addWidget(self.btn_connect)

        self.horizontalSpacer_4 = QSpacerItem(150, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_4)


        self.verticalLayout.addWidget(self.frame_4)

        self.tab = QTabWidget(self.centralwidget)
        self.tab.setObjectName(u"tab")
        self.tab.setFont(font1)
        self.tab_main = QWidget()
        self.tab_main.setObjectName(u"tab_main")
        self.horizontalLayout_15 = QHBoxLayout(self.tab_main)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setSpacing(20)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.camera_0 = CameraWidget(self.tab_main)
        self.camera_0.setObjectName(u"camera_0")
        self.camera_0.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.camera_0)

        self.camera_1 = CameraWidget(self.tab_main)
        self.camera_1.setObjectName(u"camera_1")
        self.camera_1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.camera_1)


        self.verticalLayout_4.addLayout(self.horizontalLayout_7)

        self.frame_2 = QFrame(self.tab_main)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMaximumSize(QSize(16777215, 80))
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_18.setSpacing(20)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(15, 15, 15, 15)
        self.btn_hold = QPushButton(self.frame_2)
        self.btn_hold.setObjectName(u"btn_hold")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.btn_hold.sizePolicy().hasHeightForWidth())
        self.btn_hold.setSizePolicy(sizePolicy1)

        self.horizontalLayout_18.addWidget(self.btn_hold)

        self.btn_manual = QPushButton(self.frame_2)
        self.btn_manual.setObjectName(u"btn_manual")
        sizePolicy1.setHeightForWidth(self.btn_manual.sizePolicy().hasHeightForWidth())
        self.btn_manual.setSizePolicy(sizePolicy1)

        self.horizontalLayout_18.addWidget(self.btn_manual)

        self.btn_auto = QPushButton(self.frame_2)
        self.btn_auto.setObjectName(u"btn_auto")
        sizePolicy1.setHeightForWidth(self.btn_auto.sizePolicy().hasHeightForWidth())
        self.btn_auto.setSizePolicy(sizePolicy1)

        self.horizontalLayout_18.addWidget(self.btn_auto)

        self.btn_stop = QPushButton(self.frame_2)
        self.btn_stop.setObjectName(u"btn_stop")
        sizePolicy1.setHeightForWidth(self.btn_stop.sizePolicy().hasHeightForWidth())
        self.btn_stop.setSizePolicy(sizePolicy1)

        self.horizontalLayout_18.addWidget(self.btn_stop)

        self.btn_arm = QPushButton(self.frame_2)
        self.btn_arm.setObjectName(u"btn_arm")
        sizePolicy1.setHeightForWidth(self.btn_arm.sizePolicy().hasHeightForWidth())
        self.btn_arm.setSizePolicy(sizePolicy1)

        self.horizontalLayout_18.addWidget(self.btn_arm)


        self.verticalLayout_4.addWidget(self.frame_2)


        self.horizontalLayout_15.addLayout(self.verticalLayout_4)

        self.frame_5 = QFrame(self.tab_main)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(0, 0))
        self.frame_5.setMaximumSize(QSize(250, 16777215))
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_5)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_7 = QLabel(self.frame_5)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(100, 0))
        self.label_7.setMaximumSize(QSize(100, 16777215))
        font2 = QFont()
        font2.setPointSize(12)
        self.label_7.setFont(font2)
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_8.addWidget(self.label_7)

        self.satellites = QLCDNumber(self.frame_5)
        self.satellites.setObjectName(u"satellites")
        self.satellites.setMinimumSize(QSize(0, 40))
        self.satellites.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_8.addWidget(self.satellites)


        self.verticalLayout_3.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_8 = QLabel(self.frame_5)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(100, 0))
        self.label_8.setMaximumSize(QSize(100, 16777215))
        self.label_8.setFont(font2)
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_9.addWidget(self.label_8)

        self.latitude = QLCDNumber(self.frame_5)
        self.latitude.setObjectName(u"latitude")
        self.latitude.setMinimumSize(QSize(0, 40))
        self.latitude.setMaximumSize(QSize(16777215, 40))
        self.latitude.setDigitCount(10)
        self.latitude.setProperty("value", 52.760497000000001)

        self.horizontalLayout_9.addWidget(self.latitude)


        self.verticalLayout_3.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_9 = QLabel(self.frame_5)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(100, 0))
        self.label_9.setMaximumSize(QSize(100, 16777215))
        self.label_9.setFont(font2)
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_10.addWidget(self.label_9)

        self.longitude = QLCDNumber(self.frame_5)
        self.longitude.setObjectName(u"longitude")
        self.longitude.setMinimumSize(QSize(0, 40))
        self.longitude.setMaximumSize(QSize(16777215, 40))
        self.longitude.setDigitCount(10)
        self.longitude.setProperty("value", 2.160912000000000)

        self.horizontalLayout_10.addWidget(self.longitude)


        self.verticalLayout_3.addLayout(self.horizontalLayout_10)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_10 = QLabel(self.frame_5)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(100, 0))
        self.label_10.setMaximumSize(QSize(100, 16777215))
        self.label_10.setFont(font2)
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_11.addWidget(self.label_10)

        self.volt_0 = QLCDNumber(self.frame_5)
        self.volt_0.setObjectName(u"volt_0")
        self.volt_0.setMinimumSize(QSize(0, 40))
        self.volt_0.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_11.addWidget(self.volt_0)


        self.verticalLayout_3.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_12 = QLabel(self.frame_5)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(100, 0))
        self.label_12.setMaximumSize(QSize(100, 16777215))
        self.label_12.setFont(font2)
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_13.addWidget(self.label_12)

        self.volt_1 = QLCDNumber(self.frame_5)
        self.volt_1.setObjectName(u"volt_1")
        self.volt_1.setMinimumSize(QSize(0, 40))
        self.volt_1.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_13.addWidget(self.volt_1)


        self.verticalLayout_3.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_13 = QLabel(self.frame_5)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMinimumSize(QSize(100, 0))
        self.label_13.setMaximumSize(QSize(100, 16777215))
        self.label_13.setFont(font2)
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_14.addWidget(self.label_13)

        self.volt_2 = QLCDNumber(self.frame_5)
        self.volt_2.setObjectName(u"volt_2")
        self.volt_2.setMinimumSize(QSize(0, 40))
        self.volt_2.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_14.addWidget(self.volt_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_11 = QLabel(self.frame_5)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(100, 0))
        self.label_11.setMaximumSize(QSize(100, 16777215))
        self.label_11.setFont(font2)
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_12.addWidget(self.label_11)

        self.volt_3 = QLCDNumber(self.frame_5)
        self.volt_3.setObjectName(u"volt_3")
        self.volt_3.setMinimumSize(QSize(0, 40))
        self.volt_3.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_12.addWidget(self.volt_3)


        self.verticalLayout_3.addLayout(self.horizontalLayout_12)


        self.horizontalLayout_15.addWidget(self.frame_5)

        self.tab.addTab(self.tab_main, "")
        self.tab_manual = QWidget()
        self.tab_manual.setObjectName(u"tab_manual")
        self.verticalLayout_6 = QVBoxLayout(self.tab_manual)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setSpacing(30)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.frame = QFrame(self.tab_manual)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.widget_3 = QWidget(self.frame)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(0, 0))
        self.horizontalLayout_21 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_21.setSpacing(10)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.slider_servo_0 = QSlider(self.widget_3)
        self.slider_servo_0.setObjectName(u"slider_servo_0")
        self.slider_servo_0.setMinimumSize(QSize(0, 24))
        self.slider_servo_0.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_21.addWidget(self.slider_servo_0)

        self.servo_pos_0 = QLabel(self.widget_3)
        self.servo_pos_0.setObjectName(u"servo_pos_0")

        self.horizontalLayout_21.addWidget(self.servo_pos_0)

        self.widget = QWidget(self.widget_3)
        self.widget.setObjectName(u"widget")
        self.widget.setMinimumSize(QSize(30, 0))

        self.horizontalLayout_21.addWidget(self.widget)


        self.verticalLayout_5.addWidget(self.widget_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.camera_2 = CameraWidget(self.frame)
        self.camera_2.setObjectName(u"camera_2")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.camera_2.sizePolicy().hasHeightForWidth())
        self.camera_2.setSizePolicy(sizePolicy2)
        self.camera_2.setStyleSheet(u"")
        self.camera_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.camera_2)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.slider_servo_1 = QSlider(self.frame)
        self.slider_servo_1.setObjectName(u"slider_servo_1")
        self.slider_servo_1.setMinimumSize(QSize(30, 0))
        self.slider_servo_1.setOrientation(Qt.Orientation.Vertical)

        self.verticalLayout_2.addWidget(self.slider_servo_1)

        self.servo_pos_1 = QLabel(self.frame)
        self.servo_pos_1.setObjectName(u"servo_pos_1")
        self.servo_pos_1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.servo_pos_1)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)


        self.verticalLayout_5.addLayout(self.horizontalLayout_2)


        self.horizontalLayout_19.addWidget(self.frame)

        self.textBrowser = QTextBrowser(self.tab_manual)
        self.textBrowser.setObjectName(u"textBrowser")
        self.textBrowser.setMaximumSize(QSize(450, 16777215))
        font3 = QFont()
        font3.setPointSize(10)
        self.textBrowser.setFont(font3)

        self.horizontalLayout_19.addWidget(self.textBrowser)


        self.verticalLayout_6.addLayout(self.horizontalLayout_19)

        self.widget_control = QWidget(self.tab_manual)
        self.widget_control.setObjectName(u"widget_control")
        self.widget_control.setMaximumSize(QSize(4000, 16777215))
        self.horizontalLayout_17 = QHBoxLayout(self.widget_control)
        self.horizontalLayout_17.setSpacing(30)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.frame_3 = QFrame(self.widget_control)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMinimumSize(QSize(0, 0))
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_16.setSpacing(20)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(15, 15, 15, 15)
        self.btn_relay0 = QPushButton(self.frame_3)
        self.btn_relay0.setObjectName(u"btn_relay0")
        sizePolicy.setHeightForWidth(self.btn_relay0.sizePolicy().hasHeightForWidth())
        self.btn_relay0.setSizePolicy(sizePolicy)
        self.btn_relay0.setMinimumSize(QSize(100, 50))

        self.horizontalLayout_16.addWidget(self.btn_relay0)

        self.btn_relay1 = QPushButton(self.frame_3)
        self.btn_relay1.setObjectName(u"btn_relay1")
        sizePolicy.setHeightForWidth(self.btn_relay1.sizePolicy().hasHeightForWidth())
        self.btn_relay1.setSizePolicy(sizePolicy)
        self.btn_relay1.setMinimumSize(QSize(100, 50))

        self.horizontalLayout_16.addWidget(self.btn_relay1)

        self.btn_relay2 = QPushButton(self.frame_3)
        self.btn_relay2.setObjectName(u"btn_relay2")
        sizePolicy.setHeightForWidth(self.btn_relay2.sizePolicy().hasHeightForWidth())
        self.btn_relay2.setSizePolicy(sizePolicy)
        self.btn_relay2.setMinimumSize(QSize(100, 50))

        self.horizontalLayout_16.addWidget(self.btn_relay2)

        self.btn_relay3 = QPushButton(self.frame_3)
        self.btn_relay3.setObjectName(u"btn_relay3")
        sizePolicy.setHeightForWidth(self.btn_relay3.sizePolicy().hasHeightForWidth())
        self.btn_relay3.setSizePolicy(sizePolicy)
        self.btn_relay3.setMinimumSize(QSize(100, 50))

        self.horizontalLayout_16.addWidget(self.btn_relay3)


        self.horizontalLayout_17.addWidget(self.frame_3)

        self.widget_2 = QWidget(self.widget_control)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy3)
        self.widget_2.setMaximumSize(QSize(2000, 16777215))
        self.horizontalLayout_20 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(self.widget_2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(60, 0))
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label_4)

        self.slider_speed = QSlider(self.widget_2)
        self.slider_speed.setObjectName(u"slider_speed")
        self.slider_speed.setMaximumSize(QSize(200, 16777215))
        self.slider_speed.setMinimum(1000)
        self.slider_speed.setMaximum(2000)
        self.slider_speed.setSingleStep(10)
        self.slider_speed.setPageStep(100)
        self.slider_speed.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_3.addWidget(self.slider_speed)

        self.speed = QLabel(self.widget_2)
        self.speed.setObjectName(u"speed")

        self.horizontalLayout_3.addWidget(self.speed)


        self.horizontalLayout_20.addLayout(self.horizontalLayout_3)

        self.btn_keyboard = QPushButton(self.widget_2)
        self.btn_keyboard.setObjectName(u"btn_keyboard")
        self.btn_keyboard.setMinimumSize(QSize(140, 0))

        self.horizontalLayout_20.addWidget(self.btn_keyboard)


        self.horizontalLayout_17.addWidget(self.widget_2)


        self.verticalLayout_6.addWidget(self.widget_control)

        self.tab.addTab(self.tab_manual, "")

        self.verticalLayout.addWidget(self.tab)

        PillotControllApp.setCentralWidget(self.centralwidget)

        self.retranslateUi(PillotControllApp)
        self.slider_servo_0.valueChanged.connect(self.servo_pos_0.setNum)
        self.slider_servo_1.valueChanged.connect(self.servo_pos_1.setNum)
        self.slider_speed.valueChanged.connect(self.speed.setNum)

        self.tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(PillotControllApp)
    # setupUi

    def retranslateUi(self, PillotControllApp):
        PillotControllApp.setWindowTitle(QCoreApplication.translate("PillotControllApp", u"Pilot Controll App", None))
        self.label.setText(QCoreApplication.translate("PillotControllApp", u"Pilot Control App", None))
        self.label_5.setText(QCoreApplication.translate("PillotControllApp", u"PixHawk: ", None))
        self.combo_pixhawk.setItemText(0, QCoreApplication.translate("PillotControllApp", u"/dev/ttyUSB0", None))

        self.label_6.setText(QCoreApplication.translate("PillotControllApp", u"Mega: ", None))
        self.combo_mega.setItemText(0, QCoreApplication.translate("PillotControllApp", u"/dev/ttyACM0", None))

        self.btn_connect.setText(QCoreApplication.translate("PillotControllApp", u"  Connect  ", None))
        self.camera_0.setText(QCoreApplication.translate("PillotControllApp", u"Camera 1", None))
        self.camera_1.setText(QCoreApplication.translate("PillotControllApp", u"Camera 2", None))
        self.btn_hold.setText(QCoreApplication.translate("PillotControllApp", u"HOLD", None))
        self.btn_manual.setText(QCoreApplication.translate("PillotControllApp", u"Manual ", None))
        self.btn_auto.setText(QCoreApplication.translate("PillotControllApp", u"AUTO", None))
        self.btn_stop.setText(QCoreApplication.translate("PillotControllApp", u"STOP", None))
        self.btn_arm.setText(QCoreApplication.translate("PillotControllApp", u"ARM/DISARM", None))
        self.label_7.setText(QCoreApplication.translate("PillotControllApp", u"Satellites: ", None))
        self.label_8.setText(QCoreApplication.translate("PillotControllApp", u"Latitude: ", None))
        self.label_9.setText(QCoreApplication.translate("PillotControllApp", u"Longitude: ", None))
        self.label_10.setText(QCoreApplication.translate("PillotControllApp", u"RPi 5V: ", None))
        self.label_12.setText(QCoreApplication.translate("PillotControllApp", u"10V: ", None))
        self.label_13.setText(QCoreApplication.translate("PillotControllApp", u"12V: ", None))
        self.label_11.setText(QCoreApplication.translate("PillotControllApp", u"Battery 48V: ", None))
        self.tab.setTabText(self.tab.indexOf(self.tab_main), QCoreApplication.translate("PillotControllApp", u"  Main  ", None))
        self.servo_pos_0.setText(QCoreApplication.translate("PillotControllApp", u"0", None))
        self.camera_2.setText(QCoreApplication.translate("PillotControllApp", u"Camera 1", None))
        self.servo_pos_1.setText(QCoreApplication.translate("PillotControllApp", u"0", None))
        self.textBrowser.setHtml(QCoreApplication.translate("PillotControllApp", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.btn_relay0.setText(QCoreApplication.translate("PillotControllApp", u"Relay 1", None))
        self.btn_relay1.setText(QCoreApplication.translate("PillotControllApp", u"Relay 2", None))
        self.btn_relay2.setText(QCoreApplication.translate("PillotControllApp", u"Relay 3", None))
        self.btn_relay3.setText(QCoreApplication.translate("PillotControllApp", u"Relay 4", None))
        self.label_4.setText(QCoreApplication.translate("PillotControllApp", u"Car Speed:", None))
        self.speed.setText(QCoreApplication.translate("PillotControllApp", u"1000", None))
        self.btn_keyboard.setText(QCoreApplication.translate("PillotControllApp", u"Keyboard: OFF", None))
        self.tab.setTabText(self.tab.indexOf(self.tab_manual), QCoreApplication.translate("PillotControllApp", u"  Manual Control  ", None))
    # retranslateUi

