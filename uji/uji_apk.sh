#!/bin/bash
mkdir -p hasil; f() { adb exec-out screencap -p > hasil/$1.png; }
adb shell settings put secure immersive_mode_confirmations confirmed; adb shell settings put global hide_error_dialogs 1
curl -fsSL -o SimpulSemesta.apk "https://github.com/thbwebapp/thb/releases/download/simpul-semesta-apk/SimpulSemesta.apk"
adb install -r SimpulSemesta.apk; sleep 60; adb logcat -c
adb shell am start -W -n id.thb.simpulsemesta/.MainActivity > hasil/info.txt
sleep 100; f 01judul
read W H < <(adb shell wm size | tail -1 | grep -o '[0-9]*x[0-9]*' | tr x ' '); [ "$W" -lt "$H" ] && { T=$W; W=$H; H=$T; }
k() { adb shell input tap $(python3 -c "print(int($W*$1), int($H*$2))"); }
k .2 .62; sleep 45; f 02awal; k .76 .88; sleep 15; f 03tanya; adb shell input keyevent 66; sleep 20; f 04muat; sleep 150; f 05main
adb shell input swipe $(python3 -c "print(int($W*.16),int($H*.6),int($W*.16),int($H*.42))") 5000; sleep 3; f 06jalan
k .712 .075; sleep 40; f 07tenun
adb shell input keyevent 4; sleep 12; f 08kembali1; adb shell input keyevent 4; sleep 2; f 09kembali2
adb shell dumpsys activity activities | grep -m1 "topResumedActivity" >> hasil/info.txt
adb logcat -d | grep -E "ANR in|FATAL|Capacitor|CONSOLE" | cut -c1-300 | tail -60 > hasil/log.txt
adb shell am force-stop id.thb.simpulsemesta; adb shell svc wifi disable; adb shell svc data disable; sleep 5; adb shell am start -n id.thb.simpulsemesta/.MainActivity; sleep 40; f 10luring
