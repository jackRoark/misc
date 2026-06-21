@echo off
echo Exporting verified Wi-Fi profile lists...

:: Ensure C:\temp exists
if not exist "C:\temp" mkdir "C:\temp"

set OUTPUT_FILE=C:\temp\saved_wifi_dump.txt

echo =================================================== > "%OUTPUT_FILE%"
echo   PERMANENTLY SAVED WI-FI PROFILE DIRECTORY
echo   Generated on: %DATE% %TIME%
echo =================================================== >> "%OUTPUT_FILE%"

:: ==== R5CW914WFJM ====
echo Checking R5CW914WFJM (FJM)...
echo. >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
echo DEVICE: R5CW914WFJM (FJM) >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
adb -s R5CW914WFJM shell dumpsys wifi | findstr /R /C:"ID: [0-9]* SSID:" >> "%OUTPUT_FILE%" 2>nul

:: ==== R5CWB2VQD2A ====
echo Checking R5CWB2VQD2A (D2A)...
echo. >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
echo DEVICE: R5CWB2VQD2A (D2A) >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
adb -s R5CWB2VQD2A shell dumpsys wifi | findstr /R /C:"ID: [0-9]* SSID:" >> "%OUTPUT_FILE%" 2>nul

:: ==== R5CW90C5DKR ====
echo Checking R5CW90C5DKR (DKR)...
echo. >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
echo DEVICE: R5CW90C5DKR (DKR) >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
adb -s R5CW90C5DKR shell dumpsys wifi | findstr /R /C:"ID: [0-9]* SSID:" >> "%OUTPUT_FILE%" 2>nul

:: ==== R5CX223FVMY ====
echo Checking R5CX223FVMY (VMY)...
echo. >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
echo DEVICE: R5CX223FVMY (VMY) >> "%OUTPUT_FILE%"
echo --------------------------------------------------- >> "%OUTPUT_FILE%"
adb -s R5CX223FVMY shell dumpsys wifi | findstr /R /C:"ID: [0-9]* SSID:" >> "%OUTPUT_FILE%" 2>nul

echo.
echo Filtration complete! File successfully optimized.

