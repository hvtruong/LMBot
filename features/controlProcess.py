import subprocess
import time
import pyautogui
import pygetwindow

"""Prevent Lords Mobile from freezing, can kill and restart state when neccessary"""
class ProcessController():
    def __init__(self):
        self.window_title = "Lords Mobile PC"
        self.process = "Lords Mobile PC.exe"
        self.win = self.get_window()
    
    def get_window(self):
        """Fetch the game window and return it."""
        matching_windows = pygetwindow.getWindowsWithTitle(self.window_title)
        if not matching_windows:
            return None
        return matching_windows[0]
    
    def get_region(self):
        return (self.win.left, self.win.top, self.win.width, self.win.height)
    
    def get_center_location(self):
        return (self.win.left + self.win.width / 2, self.win.top + self.win.height / 2)
    
    def is_running(self):
        result = subprocess.run(
            f'tasklist /FI "IMAGENAME eq {self.process}" /FI "STATUS eq running"',
            capture_output=True, text=True
        )
        return self.process.lower() in result.stdout.lower()
    
    def run_lords_mobile(self):
        """Runs Lords Mobile."""
        pyautogui.press("win")
        pyautogui.write("lords mobile", interval=0.1)
        time.sleep(0.5)
        pyautogui.press("enter")
        time.sleep(25)
        self.win = self.get_window()
        self.win.activate()
        pyautogui.press("esc")
        time.sleep(0.5)
        pyautogui.press("esc")
        
        if self.locate("screenshots/quitGame.png"):
            pyautogui.press("esc")