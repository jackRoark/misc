@echo off
echo Fixing HIDDEN flags on device VMY (R5CX223FVMY)...

set TARGET=R5CX223FVMY

:: 1. Clear out the hidden configurations to prevent duplicates
adb -s %TARGET% shell "cmd wifi remove-network 1" >nul 2>&1
adb -s %TARGET% shell "cmd wifi remove-network 2" >nul 2>&1
adb -s %TARGET% shell "cmd wifi remove-network 3" >nul 2>&1

:: 2. Re-inject them with explicit Windows-to-ADB quoting strings
echo Re-adding Warehouse B...
adb -s %TARGET% shell "cmd wifi connect-network aceOpa_24ghz wpa2 'aceopa9053'"
timeout /t 2 /nobreak >nul

echo Re-adding Warehouse C...
adb -s %TARGET% shell "cmd wifi connect-network aceOpa_5ghz wpa2 'aceopa9053'"
timeout /t 2 /nobreak >nul

echo Re-adding Warehouse D...
adb -s %TARGET% shell "cmd wifi connect-network ATTdybeyDS wpa2 'Aceopa9053!'"
timeout /t 2 /nobreak >nul

echo.
echo Complete! VMY's hidden network flags have been cleared.
pause