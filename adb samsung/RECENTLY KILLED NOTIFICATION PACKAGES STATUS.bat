@echo off
echo ==== RECENTLY KILLED NOTIFICATION PACKAGES STATUS ====

echo ==== FJM (R5CW914WFJM) ====
adb -s R5CW914WFJM shell "cmd package list packages -u | findstr /i /c:\"spp.push\" /c:\"soagent\" /c:\"wssyncmldm\" /c:\"signin\""
echo ----------------------------------------

echo ==== D2A (R5CWB2VQD2A) ====
adb -s R5CWB2VQD2A shell "cmd package list packages -u | findstr /i /c:\"spp.push\" /c:\"soagent\" /c:\"wssyncmldm\" /c:\"signin\""
echo ----------------------------------------

echo ==== DKR (R5CW90C5DKR) ====
adb -s R5CW90C5DKR shell "cmd package list packages -u | findstr /i /c:\"spp.push\" /c:\"soagent\" /c:\"wssyncmldm\" /c:\"signin\""
echo ----------------------------------------

echo If a device section above is blank, the packages are 100%% gone.
pause