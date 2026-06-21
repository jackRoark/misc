@echo off
echo Waking up and unlocking fleet...

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

:: Define your fleet's active PIN (Change this to your actual PIN)
set DEPLOY_PIN=1234

for %%d in (%DEVICES%) do (
    echo Unlocking device: %%d
    
    :: 1. Force the hardware screen awake
    adb -s %%d shell input keyevent KEYCODE_WAKEUP
    
    :: Small delay to allow the display to light up
    timeout /t 1 /nobreak >nul
    
    :: 2. Swipe up to reveal the keyboard matrix
    adb -s %%d shell input swipe 500 1500 500 500
    
    :: 3. Inject PIN numbers and push Enter
    adb -s %%d shell input text %DEPLOY_PIN%
    adb -s %%d shell input keyevent KEYCODE_ENTER
)

echo All connected screens are now unlocked!
