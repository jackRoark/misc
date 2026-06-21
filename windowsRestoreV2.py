# ==============================================================================
# windowsRestoreV2.py
# Dynamically restores windows to saved positions using window titles instead of 
# fragile handles.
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
        print(f"✓ Found handle {ctx['handle']} for: {ctx['title']}")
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

    # === TradingView layouts ===
    ([-19    , -1088  , 1917   , -22    ],      lambda: get_handle_from_name("bradyBunch"),      "bradyBunch"),
    ([-19    , -1088  , 1917   , -22    ],      lambda: get_handle_from_name("notes")     ,      "notes"),
    ([-1687  , -15    , 3021   , 1048   ],      lambda: get_handle_from_name("longList")  ,      "longList"),
    

    # Add more entries here as needed...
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
            print(f"⏭️  Skipped (not found): {title}")
            continue
        
        success = restore_window_direct(hwnd, rect)
        if success:
            restored += 1
            results.append({"title": title, "success": True, "reason": None})
            print(f"✅ Restored: {title}")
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