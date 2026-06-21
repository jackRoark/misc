import sys

for p in sys.path:
    print(p)
print()    
import winreg

def get_path(hive, key_path):
    with winreg.OpenKey(hive, key_path) as k:
        value, _ = winreg.QueryValueEx(k, "Path")
        return value.split(';')

system_path = get_path(
    winreg.HKEY_LOCAL_MACHINE,
    r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"
)

user_path = get_path(
    winreg.HKEY_CURRENT_USER,
    r"Environment"
)

print("SYSTEM:")
for p in system_path: print(" ", p)

print("\nUSER:")
for p in user_path: print(" ", p)