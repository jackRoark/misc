@echo off
echo Launching Display Settings menu on all devices...

:: ==== R5CW914WFJM ====
echo Opening on FJM...
adb -s R5CW914WFJM shell am start -a android.settings.DISPLAY_SETTINGS

:: ==== R5CWB2VQD2A ====
echo Opening on D2A...
adb -s R5CWB2VQD2A shell am start -a android.settings.DISPLAY_SETTINGS

:: ==== R5CW90C5DKR ====
echo Opening on DKR...
adb -s R5CW90C5DKR shell am start -a android.settings.DISPLAY_SETTINGS


:: ==== R5CX223FVMY  ====
echo Opening on VMY...
adb -s R5CX223FVMY  shell am start -a android.settings.DISPLAY_SETTINGS

echo Screens ready!
pause