@echo off
setlocal

set "PACK=com.samsung.android.fmm"
set "DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY"
set "LOG=%~dp0suspend-find-all.log"

echo.>"%LOG%"
echo Suspend run started %date% %time%>>"%LOG%"

for %%d in (%DEVICES%) do (
  echo.>>"%LOG%"
  echo === Device: %%d ===>>"%LOG%"
  echo Suspending %PACK%...>>"%LOG%"
  adb -s %%d shell cmd package suspend --user 0 %PACK%>>"%LOG%" 2>&1
  echo Checking state...>>"%LOG%"
  adb -s %%d shell dumpsys package %PACK%>>"%LOG%" 2>&1
)

echo.>>"%LOG%"
echo Done.>>"%LOG%"
echo Log written to: "%LOG%"
pause