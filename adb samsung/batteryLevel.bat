@echo off
setlocal enabledelayedexpansion

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    :: Grab the battery service data, find the first 'level' metric, and print only that line
    for /f "tokens=2 delims=: " %%a in ('adb -s %%d shell dumpsys battery ^| findstr /b /c:"  level:"') do (
        echo Device %%d Battery Level: %%a%%
    )
)

endlocal