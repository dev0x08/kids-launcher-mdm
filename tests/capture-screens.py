"""Capture actual UI from the existing APK on a clean emulator, without enrollment."""
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path
OUT = Path("screenshots")
OUT.mkdir(exist_ok=True)
PKG = "com.kidslauncher.mdm.debug"
def adb(*args, binary=False):
    return subprocess.check_output(["adb", *args], timeout=45, text=not binary)
def shot(name):
    time.sleep(1)
    data = adb("exec-out", "screencap", "-p", binary=True)
    (OUT / (name + ".png")).write_bytes(data)
    print("CAPTURED", name, flush=True)
def dump():
    for _ in range(3):
        try:
            adb("shell", "uiautomator", "dump", "/sdcard/kidspace-capture.xml")
            return ET.fromstring(adb("shell", "cat", "/sdcard/kidspace-capture.xml"))
        except Exception:
            time.sleep(1)
    raise RuntimeError("UI hierarchy unavailable")
def tap(*patterns):
    tree = dump()
    for pattern in patterns:
        for n in tree.iter("node"):
            t = n.get("text", "")
            desc = n.get("content-desc", "")
            rid = n.get("resource-id", "").split("/")[-1]
            if pattern.casefold() in [t.casefold(), desc.casefold(), rid.casefold()]:
                a = list(map(int, re.findall(r"\d+", n.get("bounds", ""))))
                if len(a) == 4 and a[2] > a[0] and a[3] > a[1]:
                    adb("shell", "input", "tap", str((a[0]+a[2])//2), str((a[1]+a[3])//2))
                    time.sleep(1)
                    return True
    return False
def home():
    adb("shell", "am", "start", "-W", "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER", "-n", PKG + "/com.kidslauncher.mdm.ui.HomeActivity")
    time.sleep(2)
def back():
    adb("shell", "input", "keyevent", "4")
    time.sleep(1)
def swipe_up():
    adb("shell", "input", "swipe", "160", "530", "160", "190", "450")
    time.sleep(1)
def find_scroll(*patterns):
    for _ in range(5):
        if tap(*patterns):
            return True
        swipe_up()
    return False
adb("install", "-r", "test-apk/app-debug.apk")
home()
shot("01-home")
if tap("home_open_apps"):
    shot("02-app-list")
    back()
home()
if tap("home_open_settings"):
    shot("03-settings-top")
    swipe_up()
    shot("04-settings-middle")
    swipe_up()
    shot("05-settings-bottom")
    home()
    if tap("home_open_settings") and find_scroll("URL máy chủ"):
        shot("06-server-url-dialog")
        back()
        if find_scroll("Đăng ký bằng mã"):
            shot("07-enrollment-dialog")
            back()
home()
adb("shell", "input", "swipe", "275", "330", "35", "330", "350")
time.sleep(1)
if any("Điều khiển nhanh" in n.get("text","") for n in dump().iter("node")):
    shot("08-quick-controls")
print("Finished capturing accessible screens; no real device enrolled.")
