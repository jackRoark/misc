@echo off
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY
set TARGET_URL=http://scan.aceopa.com

for %%d in (%DEVICES%) do (
    adb -s %%d shell am start -n com.sec.android.app.sbrowser/com.sec.android.app.sbrowser.SBrowserMainActivity -d "%TARGET_URL%" >nul 2>&1
)
echo Homepage re-opened on all devices!
