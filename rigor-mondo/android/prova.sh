#!/usr/bin/env bash
# Apre l'app in un telefono simulato e controlla: avvio, tocco, pausa in secondo piano, Indietro, rotazione
set -x
A="$ANDROID_HOME/platform-tools/adb"; P=com.igortime.footballclub.prova; O=prova; mkdir -p $O
"$ANDROID_HOME/emulator/emulator" -avd t -no-window -no-audio -no-boot-anim -no-snapshot -gpu swiftshader_indirect -memory 4096 -cores 4 > $O/emu.txt 2>&1 &
$A wait-for-device; $A version; until [ "$($A shell getprop sys.boot_completed | tr -d '\r')" = 1 ]; do sleep 3; done
sleep 15; $A shell settings put secure immersive_mode_confirmations confirmed; $A shell cmd connectivity airplane-mode enable; sleep 3
$A install -r uscita/igor-football-club-v94-prova.apk; $A logcat -c
pic() { $A exec-out screencap -p > "$O/$1.png"; }
foc() { $A shell dumpsys activity activities | grep -m1 -E "topResumedActivity|mResumedActivity" | tee -a $O/foc.txt; }
js() { python3 devtools.py "$1" | tee -a $O/js.txt; }
$A shell am start -W -n $P/com.igortime.footballclub.MainActivity | tee $O/avvio.txt; sleep 45; pic 01-avvio
$A forward tcp:9333 localabstract:webview_devtools_remote_$($A shell pidof $P | tr -d '\r')
js "navigator.userAgent+' | '+state+' | '+innerWidth+'x'+innerHeight+' | bordi '+JSON.stringify(SA94())+' | rete '+navigator.onLine+' | ponte '+!!window.IgorAndroid+' | RC '+!!window.RC"
S=($($A shell wm size | grep -oE '[0-9]+' | tail -2)); $A shell input tap $((S[0]/2)) $((S[1]*3/4)); sleep 6; pic 02-home; js "state+' '+MN.scr+' splash '+SPL.on"
js "openMode('ex')"; sleep 3; pic 03-amichevole; $A shell input keyevent BACK; sleep 2; js "'dopo Indietro: '+state+' '+MN.scr"; foc
js "localStorage.setItem('prova94','ok');openMode('ex');setTimeout(()=>document.getElementById('oPlay').click(),900);1"; sleep 8; js "document.getElementById('pRes').click();1"; sleep 4; js "M.intro=null;1"; sleep 25; pic 04-partita; js "'in campo '+state+' pausa '+M.paused+' audio '+(AC&&AC.state)+' tempo '+M.time.toFixed(1)"
$A shell input keyevent HOME; sleep 4; foc; $A shell am start -n $P/com.igortime.footballclub.MainActivity; sleep 5; pic 05-ritorno; js "'dopo secondo piano: pausa '+M.paused+' audio '+(AC&&AC.state)"
$A shell input keyevent BACK; sleep 2; js "'Indietro chiude la pausa: '+M.paused"
$A shell settings put system accelerometer_rotation 0; $A shell settings put system user_rotation 1; sleep 5; pic 06-orizzontale; js "innerWidth+'x'+innerHeight+' stato conservato '+state"
js "M.paused||togglePause(true);document.getElementById('pQuit').click();setTimeout(()=>document.getElementById('pQuit').click(),700);1"; sleep 3; js "MN.scr!=='home'&&igorBack();1"; sleep 3; js "state+' '+MN.scr"
$A shell input keyevent BACK; sleep 1; pic 07-avviso; foc; sleep 4; $A shell "input keyevent BACK; sleep 1; input keyevent BACK"; sleep 4; echo "dopo due Indietro dalla Home:" >> $O/foc.txt; foc
$A shell am force-stop $P; $A shell am start -W -n $P/com.igortime.footballclub.MainActivity; sleep 25; $A forward tcp:9333 localabstract:webview_devtools_remote_$($A shell pidof $P | tr -d '\r'); js "'salvataggio dopo riavvio: '+localStorage.getItem('prova94')"
$A shell dumpsys meminfo $P | head -40 > $O/memoria.txt; $A logcat -d | grep -iE "igortime|chromium.*(error|uncaught)|FATAL|AndroidRuntime" | tail -150 > $O/log.txt
$A emu kill || true
