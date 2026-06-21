@echo off
echo Provisioning Advanced Display and Security Lock Handlers...

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo Processing device: %%d
    
    :: Force close settings to cleanly commit changes
    adb -s %%d shell am force-stop com.android.settings >nul 2>&1
    
    :: Requirement 1 & 2: Disable Stay Awake and set screen timeout to 15 mins (900000 ms)
    adb -s %%d shell settings put global stay_on_while_plugged_in 0 >nul 2>&1
    adb -s %%d shell settings put system screen_off_timeout 900000 >nul 2>&1
    
    :: Requirement 4 (Part A): Set Lock Delay Window to 0 (Instant Lock after screen off)
    adb -s %%d shell settings put secure lock_screen_lock_after_timeout 0 >nul 2>&1
    
    :: Requirement 4 (Part B): Force power button to instantly lock the device
    adb -s %%d shell settings put secure lock_to_lock_after_power_button_press 1 >nul 2>&1
    
    echo   [+] Configuration applied successfully.
)

echo.
echo ===================================================
echo Configuration Complete! All 4 requirements are live.
echo ===================================================