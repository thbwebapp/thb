#!/bin/bash
# dijalankan di emulator GitHub: memasang APK, memulai permainan, memotret
mkdir -p hasil; f() { adb exec-out screencap -p > hasil/$1.png; }
adb install -r SimpulSemesta.apk; adb logcat -c
adb shell dumpsys package com.google.android.webview | grep versionName | head -1 > hasil/info.txt
adb shell am start -W -n id.thb.simpulsemesta/.MainActivity >> hasil/info.txt
sleep 15; f 0; sleep 75; f 1
read W H < <(adb shell wm size | tail -1 | grep -o '[0-9]*x[0-9]*' | tr x ' '); [ "$W" -lt "$H" ] && { T=$W; W=$H; H=$T; }; echo "layar $W $H" >> hasil/info.txt
k() { adb shell input tap $(python3 -c "print(int($W*$1), int($H*$2))"); }
k .2 .51; sleep 60; f 2; k .76 .865; sleep 8; f 3; adb shell input keyevent 66; sleep 120; f 4
adb shell input swipe $(python3 -c "print(int($W*.16),int($H*.6),int($W*.16),int($H*.42))") 4000; sleep 2; f 5
adb shell input keyevent 4; sleep 2; f 6; adb shell dumpsys activity activities | grep -m2 "ResumedActivity" >> hasil/info.txt
adb logcat -d | grep -iE "chromium|Capacitor|AndroidRuntime|simpul" | tail -150 > hasil/log.txt
