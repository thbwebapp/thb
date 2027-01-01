#!/bin/bash
mkdir -p hasil; A="timeout 40 adb"; f() { $A exec-out screencap -p > hasil/$1.png; echo "$(date +%T) $1 $($A shell dumpsys meminfo id.thb.simpulsemesta 2>/dev/null | grep -m1 'TOTAL PSS')" >> hasil/info.txt; }
$A shell dumpsys package com.google.android.webview | grep -m1 versionName > hasil/info.txt; $A shell settings put secure immersive_mode_confirmations confirmed; $A shell settings put global hide_error_dialogs 1
sleep 20; $A shell pm disable-user --user 0 com.google.android.apps.nexuslauncher; $A shell am force-stop com.google.android.apps.nexuslauncher; sleep 5; $A shell input keyevent 66
curl -fsSL -o SimpulSemesta.apk "https://github.com/thbwebapp/thb/releases/download/simpul-semesta-apk/SimpulSemesta.apk"
$A install -r SimpulSemesta.apk; sleep 40; $A logcat -c; (timeout 700 adb logcat > /tmp/semua.txt 2>/dev/null &)
$A shell am start -n id.thb.simpulsemesta/.MainActivity
sleep 60; f 01judul; W=2400; H=1080
k() { $A shell input tap $(python3 -c "print(int($W*$1), int($H*$2))"); }
k .19 .48; sleep 30; f 02awal; k .76 .87; sleep 12; f 03tanya; $A shell input keyevent 66; sleep 20; f 04muat; sleep 70; f 05main; sleep 80; f 06main
$A shell input swipe 384 648 384 450 4000; sleep 2; f 07jalan
k .712 .075; sleep 25; f 08tenun; $A shell input keyevent 4; sleep 8; f 09kembali
$A shell dumpsys activity activities | grep -m1 "topResumedActivity" >> hasil/info.txt
grep -E "ANR in|FATAL|Capacitor|CONSOLE|lowmemory|has died|Render process|simpulsemesta.*(kill|crash)" /tmp/semua.txt | cut -c1-260 | tail -60 > hasil/log.txt
$A shell pm clear id.thb.simpulsemesta; $A shell cmd connectivity airplane-mode enable; sleep 6; $A shell am start -n id.thb.simpulsemesta/.MainActivity; sleep 25; f 10luring; exit 0
