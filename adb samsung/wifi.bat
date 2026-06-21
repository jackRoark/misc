@echo off
echo Enabling Wi-Fi on all 4 devices...
adb -s R5CW914WFJM shell cmd wifi set-wifi-enabled enabled
adb -s R5CWB2VQD2A shell cmd wifi set-wifi-enabled enabled
adb -s R5CW90C5DKR shell cmd wifi set-wifi-enabled enabled
adb -s R5CX223FVMY shell cmd wifi set-wifi-enabled enabled

echo Waiting 3 seconds for Wi-Fi radios to turn on...
timeout /t 3 /nobreak > nul

echo Connecting to ATTuhjPG4I...
adb -s R5CW914WFJM shell "cmd wifi connect-network ssidTEST wpa2 'Tillie2021!'"
adb -s R5CWB2VQD2A shell "cmd wifi connect-network ssidTEST wpa2 'Tillie2021!'"
adb -s R5CW90C5DKR shell "cmd wifi connect-network ssidTEST wpa2 'Tillie2021!'"
adb -s R5CX223FVMY shell "cmd wifi connect-network ssidTEST wpa2 'Tillie2021!'"

echo All devices processed!
pause