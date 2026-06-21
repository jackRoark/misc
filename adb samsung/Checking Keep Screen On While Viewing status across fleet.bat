@echo off
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo ID: %%d
    adb -s %%d shell settings get system intelligent_sleep_mode
    adb -s %%d shell settings get secure adaptive_sleep
)
pause