import gc
import json
import os
import signal
import socket
import subprocess
import sys
import threading
import time

_cur_dir = os.path.dirname(os.path.realpath(__file__))
_par_dir = os.path.join(os.path.dirname(os.path.realpath(__file__)), os.path.pardir)
if _par_dir not in sys.path:
    sys.path.append(_par_dir)


from settings import CONFIG_FILE, DEFAULT_CONFIG, is_rpi
from utils.logger import logger


def get_serial():
    """
    Get serial number of the device
    :return:
    """
    if is_rpi:
        cpuserial = "0000000000000000"
        f = open('/proc/cpuinfo', 'r')
        for line in f:
            if line[0:6] == 'Serial':
                cpuserial = line[10:26].lstrip('0')
        f.close()
        return cpuserial
    else:
        return '1000000002c53404'


def check_running_proc(proc_name):
    """
    Check if a process is running or not
    :param proc_name:
    :return:
    """
    is_running = False
    cmd = "ps -aef | grep -i '%s' | grep -v 'grep' | awk '{ print $3 }'" % proc_name
    try:
        if len(os.popen(cmd).read().strip().splitlines()) > 0:
            is_running = True
    except Exception as e:
        print(f'Failed to get status of the process({proc_name}) - {e}')
    return is_running


def number_to_ordinal(n):
    """
    Convert number to ordinal number string
    """
    return "%d%s" % (n, "tsnrhtdd"[(n / 10 % 10 != 1) * (n % 10 < 4) * n % 10::4])


def get_free_gpu_size():
    gc.collect()
    if is_rpi:
        try:
            pipe = os.popen('sudo vcdbg reloc stats | grep "free memory"')
            data = pipe.read().strip()
            pipe.close()
            return data
        except OSError:
            logger.error('!!! Failed to get free GPU size! ')
            tot, used, free = map(int, os.popen('free -t -m').readlines()[-1].split()[1:])
            logger.error(f'Total: {tot}, Used: {used}, Free: {free}')
    return 0


def disable_screen_saver():
    if is_rpi:
        os.system('sudo sh -c "TERM=linux setterm -blank 0 >/dev/tty0"')


def kill_process_by_name(proc_name, args="", use_sudo=True, sig=None):
    sig = sig if sig is not None else signal.SIGKILL
    try:
        p = subprocess.Popen(['ps', '-Af'], stdout=subprocess.PIPE)
    except FileNotFoundError:
        return
    out, err = p.communicate()
    for line in out.decode().splitlines():
        if proc_name in line and (not args or args in line):
            pid = int(line.split()[1])
            logger.info(f'Found PID({pid}) of `{proc_name}`, killing with {sig}...')
            try:
                if use_sudo:
                    os.system(f'sudo kill -{sig} {pid}')
                else:
                    os.kill(pid, sig)
            except Exception as e:
                logger.error(f"Failed to kill {proc_name} - {e}")


def rotate_display(angle):
    val = {0: "normal", 90: "left", 180: "inverted", 270: "right"}[angle]
    cmd = f"DISPLAY=:0 xrandr --output HDMI-1 --rotate {val}"
    os.system(cmd)


def update_dict_recursively(dest, updated):
    """
    Update dictionary recursively.
    :param dest: Destination dict.
    :type dest: dict
    :param updated: Updated dict to be applied.
    :type updated: dict
    :return:
    """
    for k, v in updated.items():
        if isinstance(dest, dict):
            if isinstance(v, dict):
                r = update_dict_recursively(dest.get(k, {}), v)
                dest[k] = r
            else:
                dest[k] = updated[k]
        else:
            dest = {k: updated[k]}
    return dest


def get_screen_resolution():
    """
    Get resolution of the screen
    :return:
    """
    if is_rpi:
        pipe = os.popen('fbset -s')
        data = pipe.read().strip()
        pipe.close()
        for line in data.splitlines():
            if line.startswith('mode'):
                w, h = [int(p) for p in line.split('"')[1].split('x')]
                return w, h
    else:
        return 1280, 720


def turn_display_off():
    os.system("xset -display :0 dpms force off")


def turn_display_on():
    os.system("xset -display :0 dpms force on && xrefresh")


def drop_cache():
    if is_rpi:
        os.system("sudo sh -c \"echo 1 > /proc/sys/vm/drop_caches\"")
        os.system("sudo sh -c \"echo 2 > /proc/sys/vm/drop_caches\"")
        os.system("sudo sh -c \"echo 3 > /proc/sys/vm/drop_caches\"")


lock = threading.Lock()


def update_config_file(data):
    old_data = update_dict_recursively(dest=get_config(), updated=data)
    with lock:
        with open(CONFIG_FILE, 'w') as jp:
            json.dump(old_data, jp, indent=2)


def get_config():
    with lock:
        try:
            conf = json.loads(open(CONFIG_FILE).read())
        except Exception as e:
            logger.error(f"Failed to read config file ({e})")
            conf = DEFAULT_CONFIG
    return conf


def is_display_connected():
    if is_rpi:
        pipe = os.popen("tvservice -s")
        data = pipe.read().strip()
        pipe.close()
        return "off" not in data
    else:
        return True


def read_version():
    return open(os.path.join(_cur_dir, os.pardir, 'VERSION')).read()


def check_git_commit():
    """
    Compare local/remote commit datetime, and pull if any updates in the remote repo.
    :return:
    """
    p = subprocess.Popen(f'/bin/bash {_cur_dir}/git_update.sh', shell=True,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout, stderr = p.communicate()
    p.wait()
    return stdout.decode(), stderr.decode()


def to_readable_duration(m):
    r = f"{m % 60}m"
    if m >= 60:
        r = f'{(m % 1440) // 60}h ' + r
    if m >= 1440:
        r = f'{m // 1440}d ' + r
    return r


def is_numeric(val):
    try:
        float(val)
        return True
    except ValueError:
        return False


def update_system_datetime(utc_dt):
    str_new_time = utc_dt.strftime('%Y-%m-%d %H:%M:%S')
    if is_rpi:
        p = subprocess.Popen(["date --set='{}'".format(str_new_time)], shell=True)
        p.communicate()
        p.wait()
        logger.debug('Updating system date & time: {}'.format(str_new_time))
    else:
        logger.debug('Setting new UTC date & time: {}'.format(str_new_time))


def check_internet_connection(host="8.8.8.8", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
    except OSError:
        return False
    else:
        s.close()
        return True


def delay_and_reboot(delay=5):
    threading.Thread(target=_dalay_and_reboot, args=(delay, )).start()


def _dalay_and_reboot(delay=5):
    time.sleep(delay)
    os.system('sudo reboot')
