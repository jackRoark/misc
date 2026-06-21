@echo off
echo Starting Fleet Bloatware Purge Verification...
echo ==========================================================

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

:: The core packages we want to verify are dead
set VERIFY_LIST=com.facebook.services com.facebook.appmanager com.microsoft.appmanager com.samsung.android.bixby.agent com.samsung.android.bixby.wakeup

for %%d in (%DEVICES%) do (
    echo [Device %%d]
    
    for %%p in (%VERIFY_LIST%) do (
        :: Query only active packages for user 0
        adb -s %%d shell pm list packages --user 0 | findstr /C:"%%p" >nul 2>&1
        
        if errorlevel 1 (
            echo   [CLEAN] %%p is completely inactive.
        ) else (
            echo   [WARNING] %%p is still active!
        )
    )
    echo ----------------------------------------------------------
)

echo Verification complete.
pause