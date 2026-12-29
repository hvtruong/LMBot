import ctypes
import ctypes.wintypes
import pygetwindow as gw
from PIL import Image

# Connect directly to the core Windows graphic engines
user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32

def capture_hidden_window_final(window_title="Lords Mobile"):
    # 1. Find the window handle using the basic window library
    windows = gw.getWindowsWithTitle(window_title)
    if not windows:
        print(f"Error: '{window_title}' window not found! Is the game open?")
        return
        
    hwnd = windows[0]._hWnd # Safely grab the operating system window ID
    
    # 2. Extract the exact window borders and width/height
    rect = ctypes.wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    w = rect.right - rect.left
    h = rect.bottom - rect.top

    # 3. Create a clean digital canvas inside the laptop's RAM
    hdc_screen = user32.GetWindowDC(hwnd)
    hdc_mem = gdi32.CreateCompatibleDC(hdc_screen)
    hbitmap = gdi32.CreateCompatibleBitmap(hdc_screen, w, h)
    gdi32.SelectObject(hdc_mem, hbitmap)

    # 4. THE MAGIC BULLET: Force Windows to copy the hidden game layer pixels
    # The '2' at the end means PW_RENDERFULLCONTENT, which forces it to reach under overlapping apps
    user32.PrintWindow(hwnd, hdc_mem, 2)

    # 5. Save the canvas memory straight into a visual image file
    import win32ui # If win32ui works, it handles the conversion beautifully
    try:
        bmp = win32ui.CreateBitmapFromHandle(hbitmap)
        img = Image.frombuffer('RGB', (w, h), bmp.GetBitmapBits(True), 'raw', 'BGRX', 0, 1)
        print("Success! Opening the background layer image...")
        img.show()
    except Exception:
        # Fallback if win32ui causes issues: captures the bounding coordinates directly
        img = Image.grab(bbox=(rect.left, rect.top, rect.right, rect.bottom))
        print("Fallback capture successful! Opening image...")
        img.show()

    # 6. Clean up the system memory leaks so your server stays stable
    gdi32.DeleteObject(hbitmap)
    gdi32.DeleteDC(hdc_mem)
    user32.ReleaseDC(hwnd, hdc_screen)

# Run the fixed background test
capture_hidden_window_final("Lords Mobile PC")