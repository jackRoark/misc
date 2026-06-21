@echo off
echo Setting default USB configuration to File Transfer...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell svc usb setFunctions mtp true

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell svc usb setFunctions mtp true

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell svc usb setFunctions mtp true

echo Default USB behavior locked to File Transfer!
pause