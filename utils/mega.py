import serial
import threading
import time


class MegaHandler:

    def __init__(self, app):
        self.app = app
        self.arduino_mega = None

    def connect(self, port):
        try:
            self.arduino_mega = serial.Serial(port, 9600, timeout=1)
            self.arduino_mega.flush()
            self.app.display_message(f"Connected to Mega - {port}")
        except serial.SerialException as e:
            self.app.display_message(f"Error: Could not open port({port}) for Mega: {e}")

    def disconnect(self):
        if self.arduino_mega and self.arduino_mega.is_open:
            self.arduino_mega.close()
            self.app.display_message("Disconnected from Mega")

    def toggle_relay(self, idx):
        if self.arduino_mega:
            self.app.relay_states[idx] = not self.app.relay_states[idx]
            state = "ON" if self.app.relay_states[idx] else "OFF"
            command = f"Relay:{idx},{state}\n"
            try:
                self.arduino_mega.write(command.encode('utf-8'))
                self.app.display_message(f"Relay {idx + 1} {state}")
            except Exception as e:
                self.app.display_message(f"Error sending relay command: {str(e)}")

    def set_servo_position(self, idx, value):
        if self.arduino_mega:
            command = f"Servo:{idx},{value}\n"
            try:
                self.arduino_mega.write(command.encode('utf-8'))
            except Exception as e:
                self.app.display_message(f"Error sending servo command: {str(e)}")

    def start_voltage_thread(self):
        threading.Thread(target=self.update_voltage_data, daemon=True).start()

    def update_voltage_data(self):
        try:
            while self.app.running:
                if self.arduino_mega and self.arduino_mega.is_open:
                    if self.arduino_mega.in_waiting > 0:
                        data = self.arduino_mega.readline().decode('utf-8', errors='ignore').strip()
                        if data.startswith("Voltages:"):
                            try:
                                voltages = data.split(":")[1].split(",")
                                self.app.voltage_data = [float(v) for v in voltages]
                                self.app.update_voltage_display()
                            except ValueError:
                                self.app.display_message(f"Error parsing voltage data: {data}")
                time.sleep(0.1)
        except Exception as e:
            self.app.display_message(f"Error in voltage thread: {str(e)}")
