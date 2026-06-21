@echo off
echo Freezing and silencing Samsung Find My Mobile...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell "pm clear com.samsung.android.fmm"
adb -s R5CW914WFJM shell "am force-stop com.samsung.android.fmm"
adb -s R5CW914WFJM shell "pm disable-user --user 0 com.samsung.android.fmm"

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell "pm clear com.samsung.android.fmm"
adb -s R5CWB2VQD2A shell "am force-stop com.samsung.android.fmm"
adb -s R5CWB2VQD2A shell "pm disable-user --user 0 com.samsung.android.fmm"

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell "pm clear com.samsung.android.fmm"
adb -s R5CW90C5DKR shell "am force-stop com.samsung.android.fmm"
adb -s R5CW90C5DKR shell "pm disable-user --user 0 com.samsung.android.fmm"

echo Find My Mobile has been completely frozen!
pause