@echo off
echo Putting all fleet screens to sleep and locking devices...

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo Sending sleep command to device: %%d
    
    :: Force the device to go to sleep. 
    :: Because 'lock_to_lock_after_power_button_press' is set to 1, this instantly locks it.
    adb -s %%d shell input keyevent KEYCODE_SLEEP
)

echo.
echo All screens turned off and secured successfully!
pause