#!/usr/bin/env bash
set -euo pipefail
mkdir -p smoke-output
PKG=com.kidslauncher.mdm.debug
adb logcat -c
trap 'adb logcat -d -v threadtime > smoke-output/logcat.txt; adb exec-out screencap -p > smoke-output/screen.png' EXIT
adb install test-apk/app-debug.apk
adb shell am start -W -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -n "$PKG/com.kidslauncher.mdm.ui.HomeActivity"
sleep 5
adb shell pidof "$PKG"
adb shell uiautomator dump /sdcard/kidspace-window.xml
adb pull /sdcard/kidspace-window.xml smoke-output/window.xml
grep -F 'home_open_settings' smoke-output/window.xml
grep -F 'home_open_apps' smoke-output/window.xml
grep -F 'home_setup_title' smoke-output/window.xml || grep -F 'Thiết lập KidSpace' smoke-output/window.xml
echo "PASS: launcher starts and setup controls visible on API $(adb shell getprop ro.build.version.sdk)"
