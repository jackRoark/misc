@echo off
echo Launching Wi-Fi Settings menu on all devices (with Android 14 fix)...

:: ==== R5CW914WFJM (Android 16 / One UI 8) ====
echo Opening on FJM...
adb -s R5CW914WFJM shell am start -a android.settings.WIFI_SETTINGS

:: ==== R5CWB2VQD2A (Android 16 / One UI 8) ====
echo Opening on D2A...
adb -s R5CWB2VQD2A shell am start -a android.settings.WIFI_SETTINGS

:: ==== R5CW90C5DKR (Android 14 / One UI 6 Fix) ====
echo Opening on DKR...
adb -s R5CW90C5DKR shell am start -a android.settings.WIFI_SETTINGS

:: ==== R5CX223FVMY (Android 14 Fix) ====
echo Opening on VMY...
adb -s R5CX223FVMY shell am start -n com.android.settings/.Settings\$WifiSettingsActivity
