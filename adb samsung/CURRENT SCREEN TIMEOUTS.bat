@echo off
echo ==== CURRENT SCREEN TIMEOUTS (in milliseconds) ====

echo FJM (R5CW914WFJM):
adb -s R5CW914WFJM shell settings get system screen_off_timeout

echo D2A (R5CWB2VQD2A):
adb -s R5CWB2VQD2A shell settings get system screen_off_timeout

echo DKR (R5CW90C5DKR):
adb -s R5CW90C5DKR shell settings get system screen_off_timeout

echo ----------------------------------------
echo Note: 60000 = 1 min, 120000 = 2 min, 300000 = 5 min, 600000 = 10 min
pause