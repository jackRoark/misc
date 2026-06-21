adb -s R5CWB2VQD2A shell pm uninstall --user 0 com.google.android.setupwizard
adb -s R5CWB2VQD2A shell pm disable-user --user 0 com.google.android.setupwizard
adb -s R5CWB2VQD2A shell am force-stop com.google.android.setupwizard

adb -s R5CW90C5DKR shell pm uninstall --user 0 com.samsung.android.app.omcagent
adb -s R5CW90C5DKR shell am force-stop com.samsung.android.app.omcagent