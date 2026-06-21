C:\temp\platform-tools-latest-windows\platform-tools>for %s in (R5CW914WFJM R5CWB2VQD2A R5CW90C5DKR R5CX223FVMY) do @echo ==== %s ==== & echo Android: & adb -s %s shell getprop ro.build.version.release & echo OneUI: & adb -s %s shell getprop ro.build.version.oneui
==== R5CW914WFJM ====
Android:
16
OneUI:
80500
==== R5CWB2VQD2A ====
Android:
16
OneUI:
80000
==== R5CW90C5DKR ====
Android:
16
OneUI:
80500
==== R5CX223FVMY ====
Android:
14
OneUI:
60101