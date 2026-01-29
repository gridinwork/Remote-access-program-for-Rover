from pymavlink import mavutil
import threading
import time

from utils.logger import logger


class PixhawkHandler:
    def __init__(self, app):
        self.app = app
        self.pixhawk = None

    def connect(self, port):
        try:
            self.pixhawk = mavutil.mavlink_connection(port, baud=460800)
            self.pixhawk.wait_heartbeat()
            self.app.display_message(f"Connected to Pixhawk - {port}")
        except Exception as e:
            self.app.display_message(f"Error: Could not open port({port}) for Pixhawk: {e}")

    def disconnect(self):
        if self.pixhawk:
            self.pixhawk.close()
            self.app.display_message("Disconnected from Pixhawk")

    def set_manual_mode(self):
        if self.pixhawk:
            try:
                self.pixhawk.mav.set_mode_send(
                    self.pixhawk.target_system,
                    mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
                    mavutil.mavlink.MAV_MODE_MANUAL_DISARMED)
                self.app.display_message("Manual mode")
            except Exception as e:
                self.app.display_message(f"Error setting manual mode: {e}")

    def set_auto_mode(self):
        if self.pixhawk:
            try:
                self.pixhawk.mav.set_mode_send(
                    self.pixhawk.target_system,
                    mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
                    mavutil.mavlink.MAV_MODE_AUTO_ARMED)
                self.app.display_message("Auto mode")
            except Exception as e:
                self.app.display_message(f"Error setting auto mode: {e}")

    def toggle_arm(self):
        if self.pixhawk:
            try:
                if self.app.armed:
                    self.pixhawk.arducopter_disarm()
                    self.app.display_message("Disarmed")
                    self.app.armed = False
                else:
                    self.pixhawk.arducopter_arm()
                    self.app.display_message("Armed")
                    self.app.armed = True
            except Exception as e:
                self.app.display_message(f"Error toggling arm state: {e}")

    def process_pixhawk_message(self, msg):
        if msg.get_type() == 'HEARTBEAT':
            pass  # Heartbeat сообщения можно игнорировать или использовать для проверки состояния
        elif msg.get_type() == 'RC_CHANNELS':
            channels = [msg.chan1_raw, msg.chan2_raw, msg.chan3_raw, msg.chan4_raw, msg.chan5_raw, msg.chan6_raw,
                        msg.chan7_raw, msg.chan8_raw]
            self.app.display_message(f"RC Channels: {channels}")
        elif msg.get_type() == 'GPS_RAW_INT':
            self.update_gps_data(msg)
        elif msg.get_type() == 'STATUSTEXT':
            text = msg.text.decode('utf-8').strip()
            if "compass" in text.lower():
                self.app.display_message(f"Compass error: {text}")

    def update_gps_data(self, msg):
        data = {'satellites': msg.satellites_visible, 'latitude': msg.lat / 1e7, 'longitude': msg.lon / 1e7}
        logger.debug(f"GPS data - {data}")
        self.app.update_gps_display(data)

    def start_pixhawk_thread(self):
        threading.Thread(target=self.update_pixhawk_data, daemon=True).start()

    def update_pixhawk_data(self):
        try:
            while self.app.running:
                if self.pixhawk:
                    msg = self.pixhawk.recv_match(blocking=True)
                    if msg:
                        self.process_pixhawk_message(msg)
                time.sleep(0.1)
        except Exception as e:
            self.app.display_message(f"Error in Pixhawk thread: {e}")

    def send_channels(self, channels):
        if self.pixhawk:
            self.pixhawk.mav.rc_channels_override_send(
                self.pixhawk.target_system,
                self.pixhawk.target_component,
                *channels
            )
            self.app.display_message(f"Sent channels: {channels}")
