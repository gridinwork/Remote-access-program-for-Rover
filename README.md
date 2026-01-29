# Rover Remote Control

![Rover](Image/image.jpg)

[YouTube demo](https://www.youtube.com/watch?v=pDs0UOT2DJs)

## Overview
This program automates a two-wheel vehicle using a Pixhawk controller that drives a BLDC motor. It implements differential (track-style) control, processes two camera video streams, runs automatic missions, switches relay modules on and off, turns a front-mounted pan/tilt camera, and provides other useful functions. It also displays battery status from a separate ADC (external to the flight controller), enabling monitoring of multiple battery voltages. The system uses a PX4 flight controller and a Raspberry Pi (4 GB).

## Key Features
- Dual camera streaming with resolution selector and fullscreen mode.
- Manual keyboard driving with differential control and adjustable speed.
- Pixhawk control via MAVLink: connect, manual/auto modes, arm/disarm.
- RC channel override for direct motor/drive control.
- GPS status display (satellites, latitude, longitude).
- Four-channel battery voltage monitoring via Arduino Mega (ADC).
- Four relay channels for external modules.
- Two servo position controls for actuators (e.g., pan/tilt camera).
- Live log/telemetry messages in the UI.

## System Requirements & Components
**Hardware**
- Raspberry Pi 4 (4 GB) with Raspberry Pi OS.
- Pixhawk flight controller running PX4.
- BLDC motor and compatible ESC.
- Arduino Mega (relay switching + external ADC for voltages).
- 2–3 cameras (USB or Raspberry Pi Camera).
- Power supplies for 5V/10V/12V/48V rails as used by the vehicle.

**Software**
- Python 3
- Packages from `requirements.txt`:
  `pyserial`, `pymavlink`, `PySide6`, `opencv-python`, `qt_material`, `picamera2`, `lxml`, `future`

## Quick Start
1. Install system dependencies and Python packages:
   ```bash
   bash setup.sh
   ```
2. Run the app:
   ```bash
   python3 main.py
   ```
3. On first launch, the config file is created at `~/.pc/config.json`.

## Usage Examples
- **Connect controllers:** select Pixhawk and Mega serial ports and press **Connect**.
- **Switch modes:** use **Manual** or **Auto** and **Arm/Disarm** from the main tab.
- **Drive with keyboard:** enable **Keyboard: ON** and use arrow keys to steer.
- **Relays:** toggle **Relay 1–4** to switch external modules.
- **Camera control:** select resolution, double-click to fullscreen, adjust view.
- **Servos:** move servo sliders to position a pan/tilt or other actuator.

## Build & Setup Guide
1. Flash Raspberry Pi OS and enable camera/serial interfaces.
2. Wire Pixhawk to the BLDC ESC and configure PX4 for differential drive.
3. Connect Pixhawk to the Raspberry Pi via USB/serial and verify ports.
4. Connect Arduino Mega for relay control and voltage sensing.
5. Connect cameras and set device paths in `~/.pc/config.json`.
6. Run `bash setup.sh`, then launch `python3 main.py`.

## Useful Resources
- `setup.sh` for dependency installation.
- `requirements.txt` for Python packages.
- PX4 documentation: https://docs.px4.io/
- MAVLink: https://mavlink.io/en/
- Picamera2: https://github.com/raspberrypi/picamera2

## License
No license file found in this repository. All rights reserved unless stated otherwise.

## Hashtags
#Pixhawk #PX4 #RaspberryPi #MAVLink #Rover #Robotics #BLDC #RemoteControl #ComputerVision #PySide6 #OpenCV #Telemetry
