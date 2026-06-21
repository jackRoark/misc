@echo off
echo Disabling Samsung Privacy, Legal, and System Push Services...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.sec.spp.push"
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.sec.android.soagent"
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.wssyncmldm"
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.osp.app.signin"

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.sec.spp.push"
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.sec.android.soagent"
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.wssyncmldm"
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.osp.app.signin"

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.sec.spp.push"
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.sec.android.soagent"
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.wssyncmldm"
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.osp.app.signin"

echo All background notification engines have been removed!
pause