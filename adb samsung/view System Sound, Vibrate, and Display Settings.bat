@echo off
setlocal enabledelayedexpansion

set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

echo === BEFORE ===

for %%s in (%DEVICES%) do (
    echo ==== %%s ====
    echo System volume:
    adb -s %%s shell settings get system volume_system
    echo Vibrate:
    adb -s %%s shell settings get system vibrate_on
    echo Haptic feedback:
    adb -s %%s shell settings get system haptic_feedback_enabled
    echo Brightness:
    adb -s %%s shell settings get system screen_brightness
    echo Adaptive brightness:
    adb -s %%s shell settings get system screen_brightness_mode
    echo.
)

@REM echo === APPLYING CHANGES ===

@REM for %%s in (%DEVICES%) do (
@REM     rem system volume max (Samsung = 7)
@REM     adb -s %%s shell settings put system volume_system 7

@REM     rem vibrate on
@REM     adb -s %%s shell settings put system vibrate_on 1
@REM     adb -s %%s shell settings put system haptic_feedback_enabled 1

@REM     rem brightness max (0–255)
@REM     adb -s %%s shell settings put system screen_brightness 255

@REM     rem adaptive brightness off
@REM     adb -s %%s shell settings put system screen_brightness_mode 0
@REM )

@REM echo === AFTER ===

@REM for %%s in (%DEVICES%) do (
@REM     echo ==== %%s ====
@REM     echo System volume:
@REM     adb -s %%s shell settings get system volume_system
@REM     echo Vibrate:
@REM     adb -s %%s shell settings get system vibrate_on
@REM     echo Haptic feedback:
@REM     adb -s %%s shell settings get system haptic_feedback_enabled
@REM     echo Brightness:
@REM     adb -s %%s shell settings get system screen_brightness
@REM     echo Adaptive brightness:
@REM     adb -s %%s shell settings get system screen_brightness_mode
@REM     echo.
@REM )
