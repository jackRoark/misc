@echo off
echo Enabling Wi-Fi on all 4 devices...
adb -s R5CW914WFJM shell svc wifi enable
adb -s R5CWB2VQD2A shell svc wifi enable
adb -s R5CW90C5DKR shell svc wifi enable
@REM adb -s R5CX223FVMY shell svc wifi enable

echo Waiting 3 seconds for Wi-Fi radios to turn on...
timeout /t 3 /nobreak > nul

echo Connecting to ATTuhjPG4I...
:: Note: The password is wrapped in single quotes inside the shell command to prevent the "!" from causing errors.
adb -s R5CW914WFJM shell "cmd wifi connect-network ATTuhjPG4I wpa2 'Tillie2021!'"
adb -s R5CWB2VQD2A shell "cmd wifi connect-network ATTuhjPG4I wpa2 'Tillie2021!'"
adb -s R5CW90C5DKR shell "cmd wifi connect-network ATTuhjPG4I wpa2 'Tillie2021!'"
@REM adb -s R5CX223FVMY shell "cmd wifi connect-network ATTuhjPG4I wpa2 'Tillie2021!'"

echo All devices processed!
pause