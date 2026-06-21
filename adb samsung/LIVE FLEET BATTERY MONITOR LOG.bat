@echo off
setlocal enabledelayedexpansion

set LOG_FILE=fleet_battery_status.txt

echo =================================================== > "%LOG_FILE%"
echo        LIVE FLEET BATTERY MONITOR LOG              >> "%LOG_FILE%"
echo        Generated on: %date% %time%                >> "%LOG_FILE%"
echo =================================================== >> "%LOG_FILE%"
echo. >> "%LOG_FILE%"

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

echo Collecting real-time battery hardware metrics...

for %%d in (%DEVICES%) do (
    echo [Device: %%d] >> "%LOG_FILE%"
    echo --------------------------------------------------- >> "%LOG_FILE%"
    
    :: Push the direct battery dump registry data straight into our text file
    adb -s %%d shell dumpsys battery | findstr /R /C:"status" /C:"health" /C:"AC powered" /C:"USB powered" /C:"level" >> "%LOG_FILE%"
    
    echo. >> "%LOG_FILE%"
)

echo Collection complete! Handing over to VS Code...

:: Fire open the file inside your active VS Code interface instance
code "%LOG_FILE%"

endlocal