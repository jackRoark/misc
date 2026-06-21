@echo off
echo ==== CURRENT BATTERY PROTECTION STATES ====

echo FJM (R5CW914WFJM):
adb -s R5CW914WFJM shell "settings get global battery_protection && settings get global battery_protection_threshold"

echo D2A (R5CWB2VQD2A):
adb -s R5CWB2VQD2A shell "settings get global battery_protection && settings get global battery_protection_threshold"

echo DKR (R5CW90C5DKR):
adb -s R5CW90C5DKR shell "settings get global battery_protection && settings get global battery_protection_threshold"

echo DKR (R5CX223FVMY):
adb -s R5CX223FVMY shell "settings get global battery_protection && settings get global battery_protection_threshold"

pause