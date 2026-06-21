@echo off
echo ==== CLOCK, TIMEZONE, AND AUTO-SYNC STATUS ====

echo ==== FJM (R5CW914WFJM) ====
echo Auto-Time State (1=On, 0=Off):
adb -s R5CW914WFJM shell settings get global auto_time
echo Time Zone Config:
adb -s R5CW914WFJM shell settings get global time_zone
echo Internal Device Time:
adb -s R5CW914WFJM shell date
echo ----------------------------------------

echo ==== D2A (R5CWB2VQD2A) ====
echo Auto-Time State:
adb -s R5CWB2VQD2A shell settings get global auto_time
echo Time Zone Config:
adb -s R5CWB2VQD2A shell settings get global time_zone
echo Internal Device Time:
adb -s R5CWB2VQD2A shell date
echo ----------------------------------------

echo ==== DKR (R5CW90C5DKR) ====
echo Auto-Time State:
adb -s R5CW90C5DKR shell settings get global auto_time
echo Time Zone Config:
adb -s R5CW90C5DKR shell settings get global time_zone
echo Internal Device Time:
adb -s R5CW90C5DKR shell date
echo ----------------------------------------

echo ==== EXCLUDED DEVICE (R5CX223FVMY) ====
echo Auto-Time State:
adb -s R5CX223FVMY shell settings get global auto_time
echo Time Zone Config:
adb -s R5CX223FVMY shell settings get global time_zone
echo Internal Device Time:
adb -s R5CX223FVMY shell date
echo ----------------------------------------

pause