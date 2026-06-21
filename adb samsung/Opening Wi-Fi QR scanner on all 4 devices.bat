@echo off
echo Opening Wi-Fi QR scanner on all 4 devices...

:: ==== R5CW914WFJM (Android 16) ====
adb -s R5CW914WFJM shell am start -a android.settings.WIFI_SCANNING_SETTINGS

:: ==== R5CWB2VQD2A (Android 16) ====
adb -s R5CWB2VQD2A shell am start -a android.settings.WIFI_SCANNING_SETTINGS

:: ==== R5CW90C5DKR (Android 16) ====
adb -s R5CW90C5DKR shell am start -a android.settings.WIFI_SCANNING_SETTINGS

:: ==== R5CX223FVMY (Android 14) ====
adb -s R5CX223FVMY shell am start -a android.net.wifi.action.CUSTOM_SCANNING_SETTINGS 2>nul || adb -s R5CX223FVMY shell am start -a android.settings.WIFI_SETTINGS

echo Alignment complete! Use the phone cameras to scan the codes below.
pause