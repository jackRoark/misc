@echo off
echo Provisioning Warehouse Networks on Android 14 Device (VMY)...

set TARGET_DEVICE=R5CX223FVMY

:: Profile 1: Warehouse B
echo [1/3] Prompting for aceOpa_24ghz...
adb -s %TARGET_DEVICE% shell am start -a android.net.wifi.action.CUSTOM_SCANNING_SETTINGS --es "ssid" "aceOpa_24ghz" --es "security" "WPA" --es "password" "aceopa9053" >nul 2>&1 || adb -s %TARGET_DEVICE% shell am start -n com.android.settings/.Settings\$WifiSettingsActivity
echo Press any key once you have saved the profile on the screen...
pause >nul

:: Profile 2: Warehouse C
echo [2/3] Prompting for aceOpa_5ghz...
adb -s %TARGET_DEVICE% shell am start -a android.net.wifi.action.CUSTOM_SCANNING_SETTINGS --es "ssid" "aceOpa_5ghz" --es "security" "WPA" --es "password" "aceopa9053" >nul 2>&1 || adb -s %TARGET_DEVICE% shell am start -n com.android.settings/.Settings\$WifiSettingsActivity
echo Press any key once you have saved the profile on the screen...
pause >nul

:: Profile 3: Warehouse D
echo [3/3] Prompting for ATTdybeyDS...
adb -s %TARGET_DEVICE% shell am start -a android.net.wifi.action.CUSTOM_SCANNING_SETTINGS --es "ssid" "ATTdybeyDS" --es "security" "WPA" --es "password" "Aceopa9053!" >nul 2>&1 || adb -s %TARGET_DEVICE% shell am start -n com.android.settings/.Settings\$WifiSettingsActivity
echo Setup completed for VMY.
pause