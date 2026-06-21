@echo off
echo Disabling active Samsung Edge Panels...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.samsung.android.app.taskedge"
adb -s R5CW914WFJM shell "pm uninstall --user 0 com.samsung.android.app.clipboardedge"

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.samsung.android.app.taskedge"
adb -s R5CWB2VQD2A shell "pm uninstall --user 0 com.samsung.android.app.clipboardedge"

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.samsung.android.app.taskedge"
adb -s R5CW90C5DKR shell "pm uninstall --user 0 com.samsung.android.app.clipboardedge"

echo Edge Panel components uninstalled! 
pause