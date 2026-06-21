@echo off
echo Hard-blocking notification permissions for Find My Mobile...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell appops set com.samsung.android.fmm POST_NOTIFICATION ignore

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell appops set com.samsung.android.fmm POST_NOTIFICATION ignore

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell appops set com.samsung.android.fmm POST_NOTIFICATION ignore

echo Permissions successfully locked to IGNORE!
pause