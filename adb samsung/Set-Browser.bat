@echo off
echo Configuring Samsung Internet on target devices...

:: ==== R5CW914WFJM ====
echo Processing R5CW914WFJM...
adb -s R5CW914WFJM shell cmd role add-role-holder android.app.role.BROWSER com.sec.android.app.sbrowser
adb -s R5CW914WFJM shell am start -a android.intent.action.VIEW -d "http://scan.aceopa.com" -p com.sec.android.app.sbrowser

:: ==== R5CWB2VQD2A ====
echo Processing R5CWB2VQD2A...
adb -s R5CWB2VQD2A shell cmd role add-role-holder android.app.role.BROWSER com.sec.android.app.sbrowser
adb -s R5CWB2VQD2A shell am start -a android.intent.action.VIEW -d "http://scan.aceopa.com" -p com.sec.android.app.sbrowser

:: ==== R5CW90C5DKR ====
echo Processing R5CW90C5DKR...
adb -s R5CW90C5DKR shell cmd role add-role-holder android.app.role.BROWSER com.sec.android.app.sbrowser
adb -s R5CW90C5DKR shell am start -a android.intent.action.VIEW -d "http://scan.aceopa.com" -p com.sec.android.app.sbrowser

echo Done! Browser set and homepage pushed.
pause