import json
import os

APP_DIR = os.path.dirname(os.path.realpath(__file__))

ROOT_DIR = os.path.expanduser('~/.pc')
os.makedirs(ROOT_DIR, exist_ok=True)

try:
    is_rpi = 'aarch64' in os.uname()[4]
except (AttributeError, IndexError):
    is_rpi = False

DEFAULT_CONFIG = {
    'mega_port': '/dev/ttyUSB0',
    'pixhawk_port': '/dev/ttyACM0',
    'camera_0': '/dev/video0',
    'camera_1': '/dev/video2',
    "resolutions": [
        ["144", "256x144"],
        ["240", "426x240"],
        ["360", "640x360"],
        ["480", "854x480"],
        ["720", "1280x720"],
        ["1080", "1920x1080"],
        ["1440", "2560x1440"],
        ["2160", "3840 x 2160"],
        ["4320", "7680 x 4320"]
    ],
    "secondary_button_multiplier": 0.95,
    "grab_keyborad": False,
    "display": ":0.0"
}


CONFIG_FILE = os.path.join(ROOT_DIR, 'config.json')
if not os.path.exists(CONFIG_FILE):
    print("No config found! Creating the default one...")
    with open(CONFIG_FILE, 'w') as jp:
        json.dump(DEFAULT_CONFIG, jp, indent=2)


try:
    from local_settings import *
except ImportError:
    pass
