import threading
import time
from math import ceil

import cv2
import numpy as np
from PySide6.QtCore import QThread, Signal, QMutex, QMutexLocker, QSize, QEvent
from PySide6.QtGui import QImage, QPixmap, QKeySequence, QShortcut
from PySide6.QtWidgets import QLabel, QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QComboBox
from PySide6.QtCore import Qt

from settings import is_rpi
from utils.logger import logger
from utils.common import get_config

if is_rpi:
    from picamera2 import Picamera2

config = get_config()


class CameraThread(QThread):

    frame_captured = Signal(QImage)

    def __init__(self, camera_index, port, target_width, target_height):
        super().__init__()
        self.camera_index = camera_index
        self.port = port
        self.capture = None
        self.running = False
        self.mutex = QMutex()
        self.target_width = target_width
        self.target_resolution = None
        self._b_pause = threading.Event()
        self._b_pause.clear()
        self.target_height = target_height
        self._last_error_ts = 0

    def run(self):

        self.running = True
        last_ts = 0
        while self.running:
            time.sleep(.001)
            if self._b_pause.is_set():
                continue
            if self.capture is None and not self.open():
                time.sleep(1)
                continue
            with QMutexLocker(self.mutex):
                if 'picamera' in self.port:
                    ret, frame = True, self.capture.capture_array()
                else:
                    ret, frame = self.capture.read()
                if ret:
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    if self.target_resolution is not None:
                        horiz_px, vert_px = self.target_resolution
                        # TODO: skip downscale when the actual resolution is already less than target resolution
                        # if horiz_px > frame.shape[0] and vert_px > frame.shape[1]:
                            # continue
                        frame = self._fit_frame_size(frame, horiz_px, vert_px)
                    resized = self._fit_frame_size(frame)
                    image = QImage(resized.data, resized.shape[1], resized.shape[0], resized.strides[0],
                                   QImage.Format.Format_RGB888)
                    self.frame_captured.emit(image)
                else:
                    if time.time() - last_ts > 10:
                        logger.error(f"Failed to read frame from camera {self.camera_index}!")
                        last_ts = time.time()
                    self.capture = None

    def _fit_frame_size(self, frame, target_width=None, target_height=None):
        if target_width is None:
            target_width = self.target_width
        if target_height is None:
            target_height = self.target_height
        t_w, t_h = target_width, target_height
        t = np.zeros((t_h, t_w, 3)).astype(np.uint8)
        h, w = frame.shape[:2]
        if w / h > t_w / t_h:
            new_h = h * t_w // w
            r_frame = cv2.resize(frame, (t_w, new_h))
            t[ceil((t_h - new_h) / 2): t_h - (t_h - new_h) // 2, :] = r_frame
        else:
            new_w = w * t_h // h
            r_frame = cv2.resize(frame, (new_w, t_h))
            t[:, ceil((t_w - new_w) / 2): t_w - (t_w - new_w) // 2] = r_frame
        return t

    def open(self):
        logger.debug(f"Opening camera{self.camera_index} on {self.port}")
        if 'picamera' in self.port:
            self.capture = Picamera2()
            self.capture.start()
        else:
            self.capture = cv2.VideoCapture(self.port)
            if not self.capture.isOpened():
                if time.time() - self._last_error_ts > 5:
                    logger.error(f"Failed to open camera {self.camera_index}.")
                    self._last_error_ts = time.time()
                self.capture = None
                return
            self.capture.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc('M', 'J', 'P', 'G'))
            self._last_error_ts = 0
        return True

    def update_target_size(self, width, height):
        self.target_width = width
        self.target_height = height

    def resume(self):
        logger.debug(f"Resume camera - {self.camera_index}({self.port})")
        self._b_pause.clear()

    def pause(self):
        logger.debug(f"Pause camera - {self.camera_index}({self.port})")
        self._b_pause.set()
        if self.capture is not None:
            self.capture.release()
            self.capture = None

    def stop(self):
        with QMutexLocker(self.mutex):
            self.running = False
        if self.capture is not None:
            self.capture.release()
        self.quit()
        self.wait()


class CameraWidget(QWidget):

    def __init__(self, parent, ):
        super().__init__(parent)
        self.original_parent = parent
        self.camera_label = QLabel(self)
        self.camera_label.setMaximumSize(parent.screen().size())
        max_height = parent.screen().size().height()
        self.fullscreen_button = QPushButton("Fullscreen", self)
        self.fullscreen_button.clicked.connect(self.toggle_fullscreen)

        self.resolution_combo = QComboBox(self)
        self.resolution_combo.clear()
        for title, actual_resolution in reversed(config['resolutions']):
            # skip resolution if it's larger than target screen
            if int(title) > max_height:
                continue
            self.resolution_combo.addItem(title, actual_resolution)
        self.resolution_combo.setMinimumSize(QSize(140, 0))
        self.resolution_combo.currentTextChanged.connect(self._set_resolution)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0,0,0,0)
        self.layout.addWidget(self.camera_label)
        self.button_layout = QHBoxLayout()
        self.button_layout.setContentsMargins(0,0,0,0)
        self.button_layout.addStretch()
        self.button_layout.addWidget(self.resolution_combo, alignment=Qt.AlignBottom | Qt.AlignRight)
        self.button_layout.addWidget(self.fullscreen_button, alignment=Qt.AlignBottom | Qt.AlignRight)
        self.layout.addLayout(self.button_layout)
        self.setLayout(self.layout)

        self._thread = None
        self.index = 0
        self.is_full_screen = False

    def start(self, index, port):
        self.index = index
        self._thread = CameraThread(camera_index=index, port=port,
                                    target_width=self.width(), target_height=self.height())
        self._thread.frame_captured.connect(self.update_frame)
        logger.debug(f"Starting camera {self.index}")
        self._thread.start()

    def stop_camera(self):
        logger.debug(f"Stopping camera {self.index}")
        if self._thread is not None:
            self._thread.stop()

    def pause_camera(self):
        if self._thread is not None:
            self._thread.pause()

    def resume_camera(self):
        if self._thread is not None:
            self._thread.resume()

    def resizeEvent(self, event):
        if self._thread is not None:
            self._thread.update_target_size(self.width(), self.height())
        return super().resizeEvent(event)

    def update_frame(self, img):
        self.camera_label.setPixmap(QPixmap.fromImage(img))

    def toggle_fullscreen(self):
        if not self.is_full_screen:
            self.is_full_screen = True
            self.setWindowFlag(Qt.FramelessWindowHint | Qt.Window, True)
            self.showFullScreen()
        else:
            self.is_full_screen = False
            self.setWindowFlag(Qt.Window, False)
            self.showNormal()

    def setAlignment(self, *args):
        self.camera_label.setAlignment(*args)

    def setText(self, *args):
        self.camera_label.setText(*args)

    def _set_resolution(self, text):
        if self._thread is not None:
            self._thread.target_resolution = list(map(int, self.resolution_combo.currentData().split('x')))

    def exit_fullscreen(self):
        if self.is_full_screen:
            self.toggle_fullscreen()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape and self.is_full_screen:
            self.exit_fullscreen()
        else:
            super().keyPressEvent(event)

    def mouseDoubleClickEvent(self, event):
        self.toggle_fullscreen()

    def wheelEvent(self, event):
        current_index = self.resolution_combo.currentIndex()
        max_count = self.resolution_combo.count()
        if event.angleDelta().y() < 0:
            new_index = min(current_index + 1, max_count - 1)
        else:
            new_index = max(current_index - 1, 0)
        self.resolution_combo.setCurrentIndex(new_index)
