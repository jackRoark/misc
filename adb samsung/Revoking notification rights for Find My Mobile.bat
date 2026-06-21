@echo off
echo Revoking notification rights for Find My Mobile...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell cmd notification set_effects_suppressed com.samsung.android.fmm 1
adb -s R5CW914WFJM shell pm revoke com.samsung.android.fmm android.permission.POST_NOTIFICATIONS

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell cmd notification set_effects_suppressed com.samsung.android.fmm 1
adb -s R5CWB2VQD2A shell pm revoke com.samsung.android.fmm android.permission.POST_NOTIFICATIONS

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell cmd notification set_effects_suppressed com.samsung.android.fmm 1
adb -s R5CW90C5DKR shell pm revoke com.samsung.android.fmm android.permission.POST_NOTIFICATIONS

echo System tracking notifications blocked!
pause