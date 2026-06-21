@echo off
set OUTFILE=D:\_\gitRepos\misc\adb samsung\deviceidle_whitelist_260618_204643.txt

(
for %%s in (
R5CW914WFJM
R5CWB2VQD2A
R5CW90C5DKR
R5CX223FVMY
) do (
    echo ==== %%s ====
    adb -s %%s shell dumpsys deviceidle whitelist
    echo.
)
) > "%OUTFILE%"

code "%OUTFILE%"