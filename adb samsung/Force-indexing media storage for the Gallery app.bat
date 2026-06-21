@echo off
echo Force-indexing media storage for the Gallery app...

:: ==== R5CW914WFJM ====
echo Scanning FJM...
adb -s R5CW914WFJM shell content call --method scan_volume --uri content://media/external --extra volume:s:external

:: ==== R5CWB2VQD2A ====
echo Scanning D2A...
adb -s R5CWB2VQD2A shell content call --method scan_volume --uri content://media/external --extra volume:s:external

:: ==== R5CW90C5DKR ====
echo Scanning DKR...
adb -s R5CW90C5DKR shell content call --method scan_volume --uri content://media/external --extra volume:s:external

echo All galleries refreshed!
pause