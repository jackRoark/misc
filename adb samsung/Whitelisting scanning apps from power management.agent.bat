@echo off
echo Whitelisting scanning apps from power management...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell cmd device_config put jobscheduler quotas_exempt true
adb -s R5CW914WFJM shell am set-background-restriction com.sec.android.app.sbrowser unrestricted
adb -s R5CW914WFJM shell am set-background-restriction de.markusfisch.android.binaryeye unrestricted

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell cmd device_config put jobscheduler quotas_exempt true
adb -s R5CWB2VQD2A shell am set-background-restriction com.sec.android.app.sbrowser unrestricted
adb -s R5CWB2VQD2A shell am set-background-restriction de.markusfisch.android.binaryeye unrestricted

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell cmd device_config put jobscheduler quotas_exempt true
adb -s R5CW90C5DKR shell am set-background-restriction com.sec.android.app.sbrowser unrestricted
adb -s R5CW90C5DKR shell am set-background-restriction de.markusfisch.android.binaryeye unrestricted

echo Apps optimized for maximum scanning performance!
pause