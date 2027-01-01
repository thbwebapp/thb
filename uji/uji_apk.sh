#!/bin/bash
mkdir -p hasil; A="timeout 40 adb"; f() { $A exec-out screencap -p > hasil/$1.png; echo "$(date +%T) $1" >> hasil/info.txt; }; rx() { $A shell cat /proc/net/dev | awk 'NR>2 && $1!="lo:"{s+=$2} END{print s}'; }
$A shell dumpsys package com.google.android.webview | grep -m1 versionName > hasil/info.txt; $A shell settings put secure immersive_mode_confirmations confirmed; $A shell settings put global hide_error_dialogs 1
sleep 20; $A shell pm disable-user --user 0 com.google.android.apps.nexuslauncher; $A shell am force-stop com.google.android.apps.nexuslauncher; sleep 5; $A shell input keyevent 66
curl -fsSL -o SimpulSemesta.apk "https://github.com/thbwebapp/thb/releases/download/simpul-semesta-apk/SimpulSemesta.apk"; $A install -r SimpulSemesta.apk; sleep 40
buka() { a=$(rx); $A shell am start -n id.thb.simpulsemesta/.MainActivity; sleep 75; b=$(rx); echo "buka $1: terunduh $(( (b-a)/1024 )) KB" >> hasil/info.txt; }
W=2400; H=1080; k() { $A shell input tap $(python3 -c "print(int($W*$1), int($H*$2))"); }
buka pertama; f 01judul; k .19 .48; sleep 30; k .76 .87; sleep 12; $A shell input keyevent 66; sleep 90; f 05main; $A shell input tap 2225 865; sleep 1; f 06main; sleep 12; f 07jalan
g() { $A shell input tap 2310 78; sleep 15; for i in 1 2 3; do $A shell input swipe 1200 880 1200 260 400; sleep 1; done; $A shell input swipe 1200 300 1200 300 50; sleep 2; }
g; f 08tenun; $A shell am force-stop id.thb.simpulsemesta; sleep 4; buka kedua; f 09kembali; k .19 .48; sleep 80; g; f 10luring; exit 0
