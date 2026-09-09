# ==============================================================================
# windowsRestoreV2.py
# Dynamically restores windows to saved positions using window titles instead of 
# fragile, temporary handles.
# https://grok.com/c/e6f6a7a7-627c-44bd-b915-4485155b1544?rid=1369df3b-6a2c-4827-96a7-3ee7ba2a0024
# ==============================================================================

import win32gui
import win32process
import pywintypes
import traceback

def get_handle_from_name(target_title, partial_match=True, visible_only=True):
    """
    Find the current HWND (handle) for a window by its title.
    
    Args:
        target_title (str): Substring or full title to search for.
        partial_match (bool): If True, matches if target_title appears anywhere in the title (case-insensitive).
        visible_only (bool): Only consider visible windows.
    
    Returns:
        int: Window handle (HWND) if found, else None.
    """
    def enum_handler(hwnd, ctx):
        if visible_only and not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd).strip()
        if not title:
            return
        
        match = False
        if partial_match:
            match = target_title.lower() in title.lower()
        else:
            match = title.lower() == target_title.lower()
        
        if match:
            ctx['handle'] = hwnd
            ctx['title'] = title  # for debugging
    
    ctx = {'handle': None, 'title': None}
    win32gui.EnumWindows(enum_handler, ctx)
    
    if ctx['handle']:
        # print(f"✓ Found handle {ctx['handle']} for: {ctx['title']}")
        return ctx['handle']
    else:
        print(f"⚠️  Window not found: '{target_title}'")
        return None


def restore_window_direct(hwnd, rect):
    """Restore specific window by handle and rectangle"""
    if not hwnd or not win32gui.IsWindow(hwnd):
        return False
    
    try:
        # Restore/unminimize the window first
        win32gui.ShowWindow(hwnd, 9)  # SW_RESTORE = 9
        left, top, right, bottom = rect
        width = right - left
        height = bottom - top
        win32gui.MoveWindow(hwnd, left, top, width, height, True)
        return True
    except Exception:
        return False


# ==============================================================================
# Main configuration: (rect, handle_getter_lambda, descriptive_title)
# ==============================================================================
windows_to_size_back = [

    # tv chart layouts (search: '% / ')
    ([-19    , -1088  , 1917   , -22    ],  lambda: get_handle_from_name("bradyBunch"),     "CYSUSDT.P ▲ 0.2512 +13.26% / bradyBunch")     ,
    ([-19    , -1088  , 1917   , -22    ],  lambda: get_handle_from_name("notes")     ,     "PIPPINUSDT.P ▲ 0.04629 +11.33% / notes")      ,
    ([-1687  , -15    , 3021   , 1048   ],  lambda: get_handle_from_name("longList")  ,     "PIPPINUSDT.P ▲ 0.04629 +11.33% / longList")  ,
    
    # pine (left)
    ([-1680  , 20, -840, 1040]     ,lambda: get_handle_from_name("closedOrders")              ,"closedOrders — Pine Script® Editor"),
    ([-840   , 20, 0, 1040]        ,lambda: get_handle_from_name("closedPNL_I_compact — Pine Script"),"closedPNL_I_compact — Pine Script® Editor"),              
    ([-840   , 20, 0, 1040]        ,lambda: get_handle_from_name("str_psar_st_adx_volBar_200"),"str_psar_st_adx_volBar_200 — Pine Script® Editor"),
    # pine (center)               
    ([0, 0, 839, 1161]             ,lambda: get_handle_from_name("_Supertrend ")                ,"_Supertrend — Pine Script® Editor"),                
    ([839, 0, 1920, 1161]          ,lambda: get_handle_from_name("_Supertrend_alert")                ,"_Supertrend_alert — Pine Script® Editor"),                
    ([    0  ,     0, 1920 , 1161] ,lambda: get_handle_from_name("some fullscreen one")               ,"asdf"),               
    # pine (right)   
    ([1920   , -1, 2880, 1049]     ,lambda: get_handle_from_name("testStFlip_stDir")          ,"testStFlip_stDir — Pine Script® Editor"),       
    ([2880, -1, 3840, 1049]        ,lambda: get_handle_from_name("testStFlip")                ,"testStFlip — Pine Script® Editor"),                
    
    # code (left)
    ([-1688,    12,    8, 1048]    ,lambda: get_handle_from_name("phoenixRisen_dash_ordersCreate")       ,"... (Workspace) - Visual Studio Code") ,       
    ([-1688,    12,    8, 1048]    ,lambda: get_handle_from_name("phoenixRisen_webSocket-sharedMemory")  ,"... (Workspace) - Visual Studio Code") ,  
    # code (top)
    ([-12, -1080, 956, -723]       ,lambda: get_handle_from_name("log_fn_addTPs.txt")          , "websocket stuff"),
    ([-12, -795, 956, -423]        ,lambda: get_handle_from_name("websocket kline")            , "websocket stuff"),
    ([-10, -446, 3408, 558]        ,lambda: get_handle_from_name("websocket entry output")     , "websocket stuff"),
    ([949, -1080, 1909, -438]      ,lambda: get_handle_from_name("log_raw.txt ")               , "websocket stuff"),
    # code (center)
    ([    0,     0, 1920, 1161]    ,lambda: get_handle_from_name("gcf_folder_compare (Workspace)")             ,"... (Workspace) - Visual Studio Code") ,       
    ([    0,     0, 1920, 1161]    ,lambda: get_handle_from_name("phoenixRisen_2g (Workspace)")             ,"... (Workspace) - Visual Studio Code") ,       
    ([ -301,     0, 1925, 1177]    ,lambda: get_handle_from_name("phoenixRisen_bt20 (Workspace)")             ,"... (Workspace) - Visual Studio Code") ,       
    # code (right)
    ([1912,     -9, 3848, 1057]    ,lambda: get_handle_from_name("fns_misc.py - phoenixRisen_fns (Workspace)"),"... (Workspace) - Visual Studio Code") ,       
    ([1912,     -9, 3848, 1057]    ,lambda: get_handle_from_name("fns_ccxt.py - phoenixRisen_fns (Workspace)"),"... (Workspace) - Visual Studio Code") ,       
    ([1912,     -9, 3848, 1057]    ,lambda: get_handle_from_name("myFunctions.py - phoenixRisen_fns (Workspace)"),"... (Workspace) - Visual Studio Code") ,       
    ([1912,     -9, 3848, 1057]    ,lambda: get_handle_from_name("phoenixRisen_pgSQL (Workspace)"),"... (Workspace) - Visual Studio Code") ,       
    ([1912,     -9, 3848, 1057]    ,lambda: get_handle_from_name("count.pgsql - phoenixRisen_pqSQL (Workspace)"),"... (Workspace) - Visual Studio Code") ,
    # brave
    ([-1073,    20,    7, 1047]    ,lambda: get_handle_from_name("Voice - ")                      ,"Voice - (99+) Messages - Brave"),
    ([ 1913,    -2, 3261, 1057]    ,lambda: get_handle_from_name(" • ")                           ,"spotify has dot in place of dash: track • artist ") ,       
    ([ 1913,    -2, 3261, 1057]    ,lambda: get_handle_from_name("Spotify")                           ,"spotify has dot in place of dash: track • artist ") ,
    ([ 1913,    -2, 2980, 1057]    ,lambda: get_handle_from_name("Grok - Brave")                  ,"any grok page - Brave [ai-1]") ,       
    ([ 1913,    -2, 2980, 1057]    ,lambda: get_handle_from_name("Meta AI - Brave")                  ,"any grok page - Brave [ai-1]") ,       
    ([ 2932,    -2, 3847, 1057]    ,lambda: get_handle_from_name("Claude - Brave")                ,"any claude page - Brave [ai-2]") ,       
    # onenote
    ([ 2946,    -1, 3821, 1049]    ,lambda: get_handle_from_name("ai current topics - OneNote")    , "onenote"),
    ([ 1939,   498, 3774, 1033]    ,lambda: get_handle_from_name("alert or insomnia - OneNote")    , "onenote"),
    ([ 1920,    -1, 3422, 1049]    ,lambda: get_handle_from_name("specialize in SHORTS - OneNote") , "onenote"),
    ([ 1920,    -1, 3422, 1049]    ,lambda: get_handle_from_name("20 - OneNote") , "onenote"),
    ([ 1920,    -1, 3422, 1049]    ,lambda: get_handle_from_name("26-27 notes - OneNote") , "onenote"),
    
    ([ 1920,    -1, 3422, 1049]    ,lambda: get_handle_from_name("ohlcv postgres timescale async") , "onenote"),
    ([ 2533,    -1, 3840, 1049]    ,lambda: get_handle_from_name("bt master - OneNote") , "onenote"),
    # clipmate
    ([1401, 0, 1924, 1172]         ,lambda: get_handle_from_name("ClipMate Explorer"),              "ClipMate"),    
    
    # file explorer
    ([-961, 20, 7, 1047]           ,lambda: get_handle_from_name('"phoenixRisen")'),"phoenixRisen"),   
    ([-961, 20, 7, 1047]           ,lambda: get_handle_from_name("crypto"),        "tradingview"),   
    ([-961, 20, 7, 1047]           ,lambda: get_handle_from_name("File Explorer"), "quick access"),   
    # chrome
    ([-1687, 20, -608, 1047]       ,lambda: get_handle_from_name("Nirvana"),        "Nirvana"),   
    ([-1687, 20, -608, 1047]       ,lambda: get_handle_from_name("SomaFM"),        "SomaFM"),   
     
    ([1963, -1, 3847, 1056]        ,lambda: get_handle_from_name("vm-win10pro"),     "vm-win10pro (3) - 52.226.68.22:3389 - Remote Desktop Connection"),    
]

# ==============================================================================
# Restoration logic
# ==============================================================================
results = []
restored = 0
skipped = 0
failed = 0

print("Starting window restoration...\n")

for rect, handle_getter, title in windows_to_size_back:
    try:
        hwnd = handle_getter()  # Call the lambda to get current handle
        
        if hwnd is None:
            skipped += 1
            results.append({"title": title, "success": False, "reason": "Handle not found"})
            # print(f"⏭️  Skipped (not found): {title}")
            continue
        
        success = restore_window_direct(hwnd, rect)
        if success:
            restored += 1
            results.append({"title": title, "success": True, "reason": None})
            # print(f"✅ Restored: {title}")
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": "Restore failed"})
            print(f"❌ Failed to restore: {title}")
            
    except pywintypes.error as e:
        if e.winerror == 5:  # Access denied
            skipped += 1
            print(f"⛔ Skipped (access denied): {title}")
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": str(e)})
            print(f"⚠️  Error with {title}: {e}")
    except Exception as e:
        failed += 1
        results.append({"title": title, "success": False, "reason": str(e)})
        print(f"⚠️  Unexpected error with {title}: {e}")
        traceback.print_exc()

# ==============================================================================
# Summary
# ==============================================================================
print("\n" + "="*60)
print("SUMMARY")
print("="*60)
print(f"Restored::{restored}")
print(f"Skipped:::{skipped} (not found/denied)")
print(f"Failed::::{failed}")
print(f"Total:::::{len(windows_to_size_back)}")
print("="*60)

# print("\nwindowsRestoreV2.py completed.")