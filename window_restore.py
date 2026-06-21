import win32gui

def getHandleFromName(window_name):
    """Find the window handle by its name."""
    def callback(hwnd, hwnds):
        if window_name in win32gui.GetWindowText(hwnd):
            hwnds.append(hwnd)
        return True
    
    hwnds = []
    win32gui.EnumWindows(callback, hwnds)
    return hwnds[0] if hwnds else None


# Define the list of windows and their target coordinates
windows_to_size_back = [
    # ([-19, -1088, 1917, -22], lambda: getHandleFromName("Vibe - Brave")),
    # ([-19, -1088, 1917, -22], lambda: getHandleFromName("bar.pdf - Brave")),
    # # tv chart layouts (search: '% / ')
    # ([-19, -1088, 1917, -22]  , getHandleFromName('bradyBunch')),
    # ([-19, -1088, 1917, -22], 'notes'    , lambda: getHandleFromName('notes'))     ,
    ([-1687, -15, 3021, 1048], 'longList' , lambda: getHandleFromName('longList'))  ,
]



def restore_windows():
    """Restore each window to its defined size and position."""
    restored = 0
    skipped = 0
    failed = 0
    for coords, window_name, handle_func in windows_to_size_back:
        print(coords, window_name, handle_func)
        hwnd = handle_func()
        if hwnd is None:
            print(f"Skipped: {window_name} (handle not found)")
            skipped += 1
            continue
        try:
            win32gui.MoveWindow(hwnd, *coords, True)
            print(f"Restored: {window_name}")
            restored += 1
        except Exception as e:
            print(f"Failed: {window_name} ({str(e)})")
            failed += 1
    
    print(f"\nDone. Restored: {restored}, Skipped: {skipped}, Failed: {failed}")


if __name__ == "__main__":
    restore_windows()