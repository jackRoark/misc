@echo off
setlocal enabledelayedexpansion

rem Device list
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%s in (%DEVICES%) do (
    echo ==== %%s ====
    echo Android:
    adb -s %%s shell getprop ro.build.version.release
    echo OneUI:
    adb -s %%s shell getprop ro.build.version.oneui
    echo SDK Full:
    adb -s %%s shell getprop ro.build.version.sdk_full
    echo.
)
