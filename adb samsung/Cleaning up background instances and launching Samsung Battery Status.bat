@echo off
echo Cleaning up background instances and launching Samsung Battery Status settings...

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo Processing device: %%d
    
    :: Force close the settings application completely to ensure a clean window refresh
    adb -s %%d shell am force-stop com.android.settings
    
    :: Small pause to let the process die cleanly
    timeout /t 1 /nobreak >nul
)

echo.
echo Launching native Samsung Power Dashboard windows...

:: ==== R5CW914WFJM (Android 16) ====
adb -s R5CW914WFJM shell am start -n com.android.settings/.Settings\$PowerUsageSummaryActivity

:: ==== R5CWB2VQD2A (Android 16) ====
adb -s R5CWB2VQD2A shell am start -n com.android.settings/.Settings\$PowerUsageSummaryActivity

:: ==== R5CW90C5DKR (Android 16) ====
adb -s R5CW90C5DKR shell am start -n com.android.settings/.Settings\$PowerUsageSummaryActivity

:: ==== R5CX223FVMY (Android 14) ====
adb -s R5CX223FVMY shell am start -n com.android.settings/.Settings\$PowerUsageSummaryActivity

echo Battery metrics are now active on all devices!
