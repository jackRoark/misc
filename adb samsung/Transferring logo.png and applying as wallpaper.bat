@echo off
::echo Transferring logo.png and applying as wallpaper...
::
:::: ==== R5CW914WFJM ====
::echo Processing R5CW914WFJM...green
adb -s R5CW914WFJM push "D:\_\digitalArt\s23 fe phones\static\staticLogoOnGreen.png"             /sdcard/Pictures/greenStatic.png
adb -s R5CW914WFJM push "D:\_\digitalArt\s23 fe phones\moving\Moving lock screen logo_Green.mp4" /sdcard/Pictures/greenDynamic.mp4
::@REM adb -s R5CW914WFJM shell cmd wallpaper set /sdcard/Pictures/logo.png
::
:::: ==== R5CWB2VQD2A ====
::echo Processing R5CWB2VQD2A...orange
::@REM adb -s R5CWB2VQD2A push "c:\temp\logo.png" /sdcard/Pictures/logo.png
adb -s R5CWB2VQD2A push "D:\_\digitalArt\s23 fe phones\static\staticLogoOnOrange.png"                 /sdcard/Pictures/orangeStatic.png
adb -s R5CWB2VQD2A push "D:\_\digitalArt\s23 fe phones\moving\Moving lock screen logo.mp4_Orange.mp4" /sdcard/Pictures/orangeDynamic.mp4
::@REM adb -s R5CWB2VQD2A shell cmd wallpaper set /sdcard/Pictures/logo.png
::
:::: ==== R5CW90C5DKR ====
::echo Processing R5CW90C5DKR...blue
adb -s R5CW90C5DKR push "D:\_\digitalArt\s23 fe phones\static\staticLogoOnBlue.png"             /sdcard/Pictures/blueStatic.png
adb -s R5CW90C5DKR push "D:\_\digitalArt\s23 fe phones\moving\Moving lock screen logo_blue.mp4" /sdcard/Pictures/blueDynamic.mp4
@REM adb -s R5CW90C5DKR shell cmd wallpaper set /sdcard/Pictures/logo.png

echo ********check green dir
@REM adb -s R5CW914WFJM shell rm -rf /sdcard/Pictures  
adb -s R5CW914WFJM shell ls     /sdcard/Pictures
echo ********check orange dir
@REM adb -s R5CWB2VQD2A shell rm -rf /sdcard/Pictures               
adb -s R5CWB2VQD2A shell ls     /sdcard/Pictures     
echo ********check blue dir
@REM adb -s R5CW90C5DKR shell rm -rf /sdcard/Pictures
adb -s R5CW90C5DKR shell ls     /sdcard/Pictures


pause