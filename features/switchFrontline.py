import pyautogui
import time

class FrontlineSwitcher():
    
    FRONTLINES = ["cav", "inf", "range"]
    
    def __init__(self, clicker):
        self.clicker = clicker
        self.counter = 0
        self.lastSwitchTime = time.time()

    def switchFrontline(self, switchTime=300):
        if time.time() - self.lastSwitchTime < switchTime:
            return
        
        paths = {
            "avatarLocation": "screenshots/botLocation/avatar.png",
            "formationLocation": "screenshots/switchFront/formation.png",
            "frontline": f'screenshots/switchFront/{self.FRONTLINES[self.counter % 3]}.png',
            "apply": "screenshots/switchFront/apply.png"
        }

        for _, path in paths.items():
            self.clicker.wait_til_appear_and_click(path)
        
        self.counter += 1
        self.lastSwitchTime = time.time()
        time.sleep(1)
        pyautogui.press("esc")