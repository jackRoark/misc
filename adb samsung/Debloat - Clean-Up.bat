@echo off
setlocal enabledelayedexpansion

:: Define all 4 devices
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

:: The Hit List: Bloatware packages to be aggressively deactivated/uninstalled
set BLOAT_LIST=com.facebook.services com.facebook.appmanager com.microsoft.appmanager com.samsung.android.bixby.agent com.samsung.android.bixby.wakeup com.samsung.android.game.gos com.samsung.android.coldwalletservice com.samsung.android.forest com.samsung.android.rubin.app com.sec.android.app.samsungapps

echo Aggressively stripping bloatware profiles from devices...
echo ==========================================================

for %%d in (%DEVICES%) do (
    echo Processing Device: %%d
    
    for %%p in (%BLOAT_LIST%) do (
        :: Force-stop the app if it's currently running
        adb -s %%d shell am force-stop %%p >nul 2>&1
        
        :: Clear its cache data
        adb -s %%d shell pm clear %%p >nul 2>&1
        
        :: Completely uninstall the package for the default user profile
        adb -s %%d shell pm uninstall -k --user 0 %%p >nul 2>&1
        
        echo   [-] Deactivated and purged: %%p
    )
    echo ----------------------------------------------------------
)

echo Cleanup complete! The selected consumer bloatware can no longer run.
pause