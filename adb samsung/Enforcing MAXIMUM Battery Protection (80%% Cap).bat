@echo off
echo Enforcing MAXIMUM Battery Protection (80%% Cap)...

:: ==== R5CW914WFJM ====
adb -s R5CW914WFJM shell "settings put global battery_protection 1"
adb -s R5CW914WFJM shell "settings put global battery_protection_threshold 80"

:: ==== R5CWB2VQD2A ====
adb -s R5CWB2VQD2A shell "settings put global battery_protection 1"
adb -s R5CWB2VQD2A shell "settings put global battery_protection_threshold 80"

:: ==== R5CW90C5DKR ====
adb -s R5CW90C5DKR shell "settings put global battery_protection 1"
adb -s R5CW90C5DKR shell "settings put global battery_protection_threshold 80"

echo All target devices locked at 80%% charging capacity!
pause