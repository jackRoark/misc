@echo off
:MENU
cls
echo ===================================================
echo     ANDROID 14 (VMY) QUICK PROVISIONING HELPER
echo ===================================================
echo  First: On the phone screen, tap "Add network" (+)
echo ===================================================
echo.
echo  Choose a profile to auto-type:
echo  [1] Auto-type Name: aceOpa_24ghz    Password: aceopa9053
echo  [2] Auto-type Name: aceOpa_5ghz     Password: aceopa9053
echo  [3] Auto-type Name: ATTdybeyDS      Password: Aceopa9053!
echo  [4] Open/Reset Wi-Fi Screen on VMY
echo  [5] Exit
echo.
set /p choice="Enter choice (1-5): "

if "%choice%"=="1" goto WAREHOUSE_B
if "%choice%"=="2" goto WAREHOUSE_C
if "%choice%"=="3" goto WAREHOUSE_D
if "%choice%"=="4" goto RESET_SCREEN
if "%choice%"=="5" exit
goto MENU

:RESET_SCREEN
echo Resetting VMY screen to Wi-Fi settings...
adb -s R5CX223FVMY shell am force-stop com.android.settings
timeout /t 1 /nobreak >nul
adb -s R5CX223FVMY shell am start -n com.android.settings/.Settings\$WifiSettingsActivity
pause
goto MENU

:WAREHOUSE_B
echo.
echo [STEP 1] Ensure your cursor is blinking inside the "Network name" field.
pause
adb -s R5CX223FVMY shell input text "aceOpa_24ghz"
echo Name entered. 
echo.
echo [STEP 2] Tap "Security", choose WPA/WPA2-Personal, then click the "Password" box.
pause
adb -s R5CX223FVMY shell input text "aceopa9053"
echo Password entered. Tap "Save" on the phone.
pause
goto MENU

:WAREHOUSE_C
echo.
echo [STEP 1] Ensure your cursor is blinking inside the "Network name" field.
pause
adb -s R5CX223FVMY shell input text "aceOpa_5ghz"
echo Name entered.
echo.
echo [STEP 2] Tap "Security", choose WPA/WPA2-Personal, then click the "Password" box.
pause
adb -s R5CX223FVMY shell input text "aceopa9053"
echo Password entered. Tap "Save" on the phone.
pause
goto MENU

:WAREHOUSE_D
echo.
echo [STEP 1] Ensure your cursor is blinking inside the "Network name" field.
pause
adb -s R5CX223FVMY shell input text "ATTdybeyDS"
echo Name entered.
echo.
echo [STEP 2] Tap "Security", choose WPA/WPA2-Personal, then click the "Password" box.
pause
adb -s R5CX223FVMY shell input text "Aceopa9053%!"
echo Password entered. Tap "Save" on the phone.
pause
goto MENU