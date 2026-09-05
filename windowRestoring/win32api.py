# ==============================================================================
# https://chat.deepseek.com/share/0yn00e7685gbwr95n1
# use 
# win32api.py to get current handles for "longList", "Phemex"  
# and 
# win32api_restore.py reposiiton
# https://claude.ai/chat/432b5a94-f4c7-4e19-a874-9a118c7a5889
# to be found, they ahve to be restored/maximized but to be restored
# (repositioned), the can be minimized
# ==============================================================================
import win32gui
import win32process
from tabulate import tabulate
import json

def save_windows():
    windows = []
    def enum_handler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            title = win32gui.GetWindowText(hwnd)
            class_name = win32gui.GetClassName(hwnd)
            rect = win32gui.GetWindowRect(hwnd)
            if any(x in title for x in (  #use any ohne not and all mit not, ie: if all(x not in title...)
                                        # "phoenixRisen_fns", # (find any string) 
                                        # "Brave", 
                                        # "Chrome", 
                                        "OneNote",
                                        # "Code",
                                        # "log_", "Python: ",
                                        # "/ longList", "/ notes", "/ bradyBunch", # tv layouts
                                        # "Pine",
                                        # "ordersCreating",
                                        # "Edge",
                                        # "ClipMate",
                                        # # " ", # space (all)
                                        # "(Workspace)",
                                        )
                   ): # this is a tuple so for one only, leave a comma|||||||||||||||||

                windows.append({
                    '': f'{""}', # 4 space indent for copy-paste
                    'handle': f'({hwnd}',
                    'rect': f',[{rect[0],rect[1],rect[2],rect[3]}]'.translate(str.maketrans("","",")(")),
                    'title': f',"{title}"),',
                    # 'pid': pid,
                    # 'class': class_name,
                    # https://chat.deepseek.com/a/chat/s/3701b65c-0a47-45a1-b945-1e9a92234135 ^^^
                })
                # print(f'({hwnd},  [{rect[0],rect[1],rect[2],rect[3]}],     {title}),')
    win32gui.EnumWindows(enum_handler, None)
    return windows

list_windows = save_windows()
# print(list_windows);quit()
# just adds col with count    
for i, row in enumerate(list_windows): row["#"] = i # comment out to copy-paste
# list_windows_sorted = sorted(list_windows, key=lambda x: x['title'])
import datetime
print(f'now::{datetime.datetime.now()}')
print(tabulate(list_windows, headers="keys"))
quit()

# import pandas as pd
# df = pd.DataFrame(list_windows)
# print(df.to_string(index=False))

## def save_better():
##     import win32gui
##     import win32process
##     import psutil  # pip install psutil
##     
##     hwnd = 12345  # Example
##     _, pid = win32process.GetWindowThreadProcessId(hwnd)
##     title = win32gui.GetWindowText(hwnd)
##     class_name = win32gui.GetClassName(hwnd)
##     
##     # Get executable path (more stable than just PID)
##     try:
##         process = psutil.Process(pid)
##         exe_path = process.exe()
##         cmdline = process.cmdline()
##     except:
##         exe_path = ""
##         cmdline = []
##     
##     return {
##         "pid": pid,
##         "title": title,
##         "class": class_name,
##         "exe": exe_path,
##         "rect": win32gui.GetWindowRect(hwnd)
##     }