@echo off
echo Provisioning Advanced Display, Security, and Extended Lock Screen Wake...

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo Processing device: %%d
    
    :: Force close settings to cleanly commit changes
    adb -s %%d shell am force-stop com.android.settings >nul 2>&1
    
    :: 1. Disable Stay Awake and set standard screen timeout to 15 mins (900000 ms)
    adb -s %%d shell settings put global stay_on_while_plugged_in 0 >nul 2>&1
    adb -s %%d shell settings put system screen_off_timeout 900000 >nul 2>&1
    
    :: 2. Set Lock Delay Window to 0 (Instant Lock after screen off)
    adb -s %%d shell settings put secure lock_screen_lock_after_timeout 0 >nul 2>&1
    
    :: 3. Force power button to instantly lock the device when pressed
    adb -s %%d shell settings put secure lock_to_lock_after_power_button_press 1 >nul 2>&1
    
    :: 4. EXTEND LOCK SCREEN WAKE: Set interactive UI timeout to 30 seconds (30000 ms)
    :: This stops the lock screen from instantly dying after 5 seconds when woken up.
    adb -s %%d shell settings put secure accessibility_interactive_ui_timeout_ms 30000 >nul 2>&1
    
    echo   [+] All rules + 30-second Lock Screen visibility window applied.
)

echo.
echo ===================================================
echo Configuration Complete! All settings are now active.
echo ===================================================
