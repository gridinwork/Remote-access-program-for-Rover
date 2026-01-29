#!/usr/bin/env python

import os

import glob
from functools import partial
import serial.tools.list_ports
from PySide6.QtCore import Qt, QEvent
from PySide6.QtGui import QShortcut, QKeySequence

from utils.mega import MegaHandler
from utils.pixhawk import PixhawkHandler
from utils.common import get_config
from PySide6 import QtGui
from qt_material import apply_stylesheet
import sys
from settings import APP_DIR, is_rpi
from ui.ui_pc import Ui_PillotControllApp
import traceback
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton
from utils.logger import logger


class PilotControlApp(QMainWindow):

    running = True
    connected = False
    armed = False
    voltage_data = [0.0, 0.0, 0.0, 0.0]
    relay_states = [False, False, False, False]
    speed = 1000
    secondary_button = False
    secondary_button_multiplier: int = 1
    grab_keyboard = False
    keyboard_control = False
    manual_control = False
    key_pressed = {
        Qt.Key.Key_Up: False,
        Qt.Key.Key_Down: False,
        Qt.Key.Key_Left: False,
        Qt.Key.Key_Right: False,
    }

    def __init__(self, conf):
        super().__init__()
        self.ui = Ui_PillotControllApp()
        self.ui.setupUi(self)

        self.pixhawk = PixhawkHandler(app=self)
        self.mega = MegaHandler(app=self)

        # Populate serial ports
        ports = [p.device for p in serial.tools.list_ports.comports()]
        logger.debug(f"Available serial ports: {ports}")
        self.ui.combo_mega.clear()
        self.ui.combo_pixhawk.clear()
        for port in ports:
            self.ui.combo_mega.addItem(port)
            self.ui.combo_pixhawk.addItem(port)
        self.secondary_button_multiplier = conf.get("secondary_button_multiplier")
        if conf.get('mega_port') and conf['mega_port'] in ports:
            self.ui.combo_mega.setCurrentText(conf['mega_port'])
        if conf.get('pixhawk_port') and conf['pixhawk_port'] in ports:
            self.ui.combo_pixhawk.setCurrentText(conf['pixhawk_port'])

        # Bind events
        for btn in self.findChildren(QPushButton):
            try:
                btn.released.connect(partial(self._on_btn, btn.objectName().split('_')[1]))
            except:
                ...
        self.ui.slider_servo_0.valueChanged.connect(lambda value: self.set_servo_position(0, value))
        self.ui.slider_servo_1.valueChanged.connect(lambda value: self.set_servo_position(1, value))
        self.ui.slider_speed.valueChanged.connect(self.update_speed_value)

        self.ui.tab.currentChanged.connect(self._on_tab_changed)

        # Setup shortcuts
        self.grab_keyboard = conf.get('grab_keyboard', False)
        if not(self.grab_keyboard):
            for k in {'Up', 'Down', 'Left', 'Right'}:
                QShortcut(QKeySequence(k), self, partial(self.handle_key, k))

        self.installEventFilter(self)

        self.mega.start_voltage_thread()
        self.pixhawk.start_pixhawk_thread()

        # if is_rpi or True:
        if is_rpi:
            # Start camera widgets
            for i in range(2):
                getattr(self.ui, f"camera_{i}").start(index=i, port=conf.get(f'camera_{i}', f'/dev/video{i}'))
            # Display the 2nd camera on the manual tab.
            self.ui.camera_2.start(index=2, port=conf.get('camera_1', '/dev/video2'))
        self.showMaximized()
        self._on_tab_changed()

    def _on_tab_changed(self):
        if self.ui.tab.currentIndex() == 0:
            self.ui.camera_0.resume_camera()
            self.ui.camera_1.resume_camera()
            self.ui.camera_2.pause_camera()
        else:
            self.ui.camera_0.pause_camera()
            self.ui.camera_1.pause_camera()
            self.ui.camera_2.resume_camera()

    def handle_key(self, k):
        if not self.manual_control:
            return
        self.key_pressed[getattr(Qt.Key, f"Key_{k}")] = True
        self.send_manual_control()

    def send_manual_control(self):
        channels = [1000] * 8

        self.secondary_button = False
        # if-elif block to ensure that Up and Down key never work together
        if self.key_pressed[Qt.Key.Key_Up]:
            self.secondary_button = True
            # channels[0] = speed
            # channels[1] = speed
            # channels[3] = 1000
            channels[4] = self.speed
            channels[5] = self.speed
            # channels[6] = 1000
        elif self.key_pressed[Qt.Key.Key_Down]:
            self.secondary_button = True
            # channels[0] = speed
            # channels[1] = speed
            channels[3] = self.speed
            # channels[4] = 1000
            # channels[5] = 1000
            channels[6] = self.speed

        # the same for Left and Right, but it should take into account if up/down is pressed or not
        if self.secondary_button:
            adjusted_speed = int(self.speed * self.secondary_button_multiplier)
            if self.key_pressed[Qt.Key.Key_Right]:
                # channels[0] = speed
                # channels[1] = speed
                # channels[3] = self.speed
                channels[4] = adjusted_speed
                channels[5] = self.speed
                # channels[6] = 1000
            elif self.key_pressed[Qt.Key.Key_Left]:
                # channels[0] = speed
                # channels[1] = speed
                # channels[3] = 1000
                channels[4] = self.speed
                channels[5] = adjusted_speed
                # channels[6] = self.speed
        else:
            if self.key_pressed[Qt.Key.Key_Right]:
                # channels[0] = speed
                # channels[1] = speed
                channels[3] = self.speed
                # channels[4] = 1000
                channels[5] = self.speed
                # channels[6] = 1000
            elif self.key_pressed[Qt.Key.Key_Left]:
                # channels[0] = speed
                # channels[1] = speed
                # channels[3] = 1000
                channels[4] = self.speed
                # channels[5] = 1000
                channels[6] = self.speed

        self.pixhawk.send_channels(channels)
        self.display_message(f"Manual control: Sent {channels}")

    def _on_btn(self, k):
        logger.debug(f"Button `{k}` is pressed.")
        if k == 'hold':
            pass
        elif k == 'connect':
            if self.connected:
                try:
                    self.mega.disconnect()
                    self.pixhawk.disconnect()
                    self.connected = False
                    self.ui.btn_connect.setText("Connect")
                except Exception as e:
                    self.display_message(f"Error in disconnect: {e}")
            else:
                try:
                    self.mega.connect(self.ui.combo_mega.currentText())
                    self.pixhawk.connect(self.ui.combo_pixhawk.currentText())
                    self.connected = True
                    self.ui.btn_connect.setText("Disconnect")
                except Exception as e:
                    self.display_message(f"Error in connect: {e}")
                    self.connected = False
        elif k == 'manual':
            try:
                self.pixhawk.set_manual_mode()
            except Exception as e:
                self.display_message(f"Error in set_manual_mode: {e}")
        elif k == 'auto':
            try:
                self.pixhawk.set_auto_mode()
            except Exception as e:
                self.display_message(f"Error in set_auto_mode: {e}")
        elif k == 'stop':
            pass
        elif k == 'arm':
            try:
                self.pixhawk.toggle_arm()
            except Exception as e:
                self.display_message(f"Error in toggle_arm: {e}")
        elif k == 'keyboard':
            self.manual_control = not self.manual_control
            if self.grab_keyboard:
                if self.manual_control:
                    self.grabKeyboard()
                else:
                    self.releaseKeyboard()
            self.ui.btn_keyboard.setText("Keyboard ON" if self.manual_control else "Keyboard OFF")
            self.display_message(f"Keyboard control {'enabled' if self.manual_control else 'disabled'}")
        elif k.startswith('relay'):
            index = int(k[-1])
            try:
                self.mega.toggle_relay(index)
            except Exception as e:
                self.display_message(f"Error in toggle_relay({index}): {e}")

    def set_servo_position(self, idx, value):
        try:
            self.mega.set_servo_position(idx, value)
        except Exception as e:
            self.display_message(f"Error in set_servo_position: {e}")

    def update_voltage_display(self):
        try:
            for i in range(4):
                getattr(self.ui, f"volt_{i}").display(self.voltage_data[i])
        except Exception as e:
            self.display_message(f"Error in update_voltage_display: {e}")

    def update_gps_display(self, data: dict):
        try:
            for k, v in data.items():
                getattr(self.ui, k).display(v)
        except Exception as e:
            print(f"Error in update_gps_display: {e}")
            self.display_message(f"Error in update_gps_display: {e}")

    def update_speed_value(self, value):
        self.speed = value
        self.display_message(f"Speed updated to: {value}")

    def eventFilter(self, source, event):
        if event.type() == QEvent.Type.KeyPress:
            return self.on_key_press(event)
        elif event.type() == QEvent.Type.KeyRelease:
            return self.on_key_release(event)
        return super().eventFilter(source, event)

    def on_key_press(self, event):
        if not self.manual_control:
            return False
        key = event.key()
        if key in self.key_pressed and not self.key_pressed[key]:
            self.key_pressed[key] = True
            self.send_manual_control()

    def on_key_release(self, event):
        if not self.manual_control:
            return False
        key = event.key()
        if key in self.key_pressed and self.key_pressed[key]:
            self.key_pressed[key] = False
            self.send_manual_control()

    def display_message(self, message):
        logger.debug(f"Displaying message - \"{message}\"")
        self.ui.textBrowser.append(message)
        self.ui.textBrowser.moveCursor(QtGui.QTextCursor.MoveOperation.End)

    def closeEvent(self, event):
        self.running = False
        for i in range(3):
            getattr(self.ui, f"camera_{i}").stop_camera()
        return super().closeEvent(event)


if __name__ == '__main__':
    conf = get_config()
    # Configure some environmental variables
    os.environ['QT_API'] = 'pyside6'
    os.environ['QT_AUTO_SCREEN_SCALE_FACTOR'] = '1'
    os.environ["DISPLAY"] = conf.get("display", ":0.0")

    sys._excepthook = sys.excepthook

    def exception_hook(exctype, value, exc_tb):
        logger.error(f'!!!! Crashed! Exctype: {exctype}, Value: {value}, Traceback: {traceback.format_tb(exc_tb)}')
        getattr(sys, "_excepthook")(exctype, value, exc_tb)
        sys.exit(1)

    sys.excepthook = exception_hook

    logger.info("========== Starting PilotControl App ==========")

    app = QApplication(sys.argv)
    for font in glob.glob(os.path.join(APP_DIR, 'font', '*.ttf')):
        QtGui.QFontDatabase.addApplicationFont(font)
    apply_stylesheet(app, theme='dark_lightgreen.xml', invert_secondary=False)

    pc_form = PilotControlApp(conf)
    pc_form.show()
    sys.exit(app.exec())
