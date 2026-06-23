@echo off
REM Block Samsung Find My Mobile – corrected order (set ignore LAST)

set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%s in (%%DEVICES%%) do (
  echo === %%s ===
  adb -s %%s shell am force-stop com.samsung.android.fmm
  REM don't pm clear – it wipes the appops we just set
  
  adb -s %%s shell cmd appops set --user 0 com.samsung.android.fmm POST_NOTIFICATION ignore
  adb -s %%s shell cmd appops set --user 0 com.samsung.android.mdecservice POST_NOTIFICATION ignore 2>nul

  adb -s %%s shell cmd appops get com.samsung.android.fmm POST_NOTIFICATION
)

echo Done. Reboot to flush the last toast.
pause