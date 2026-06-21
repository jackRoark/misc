@echo off
echo Provisioning all 4 devices with Warehouse B, C, and D networks...

:: Define target configurations
set SSID1=aceOpa_24ghz
set PASS1=aceopa9053

set SSID2=aceOpa_5ghz
set PASS2=aceopa9053

set SSID3=ATTdybeyDS
set PASS3=Aceopa9053!

:: Device list
set DEVICES=R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY

for %%d in (%DEVICES%) do (
    echo.
    echo --------------------------------------------
    echo Sending profiles to device: %%d
    echo --------------------------------------------
    
    :: Push configuration requests through the universal background network interface
    adb -s %%d shell "cmd network_stack wifi connect-network '%SSID1%' wpa2 '%PASS1%'" >nul 2>&1
    echo   [+] %SSID1% sent
    
    adb -s %%d shell "cmd network_stack wifi connect-network '%SSID2%' wpa2 '%PASS2%'" >nul 2>&1
    echo   [+] %SSID2% sent
    
    adb -s %%d shell "cmd network_stack wifi connect-network '%SSID3%' wpa2 '%PASS3%'" >nul 2>&1
    echo   [+] %SSID3% sent
)

echo.
echo Complete! Run the export log utility to verify the update across your profile list.
