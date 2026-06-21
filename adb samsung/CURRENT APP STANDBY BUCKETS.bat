@echo off
echo ==== CURRENT APP STANDBY BUCKETS ====

echo FJM (R5CW914WFJM):
echo Samsung Internet: 
adb -s R5CW914WFJM shell am get-standby-bucket com.sec.android.app.sbrowser
echo Binary Eye: 
adb -s R5CW914WFJM shell am get-standby-bucket de.markusfisch.android.binaryeye
echo ----------------------------------------

echo D2A (R5CWB2VQD2A):
echo Samsung Internet: 
adb -s R5CWB2VQD2A shell am get-standby-bucket com.sec.android.app.sbrowser
echo Binary Eye: 
adb -s R5CWB2VQD2A shell am get-standby-bucket de.markusfisch.android.binaryeye
echo ----------------------------------------

echo DKR (R5CW90C5DKR):
echo Samsung Internet: 
adb -s R5CW90C5DKR shell am get-standby-bucket com.sec.android.app.sbrowser
echo Binary Eye: 
adb -s R5CW90C5DKR shell am get-standby-bucket de.markusfisch.android.binaryeye
echo ----------------------------------------

pause