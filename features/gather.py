import pyautogui
import time
import pygetwindow
import random
import keyboard

class GatherController():
    def __init__(self, win, region, center_location, clicker):
        self.win = win
        self.region = region
        self.center_location = center_location
        self.clicker = clicker
    
    def zoom_out(self):
        pyautogui.moveTo(self.center_location)
        for _ in range(20):
            pyautogui.scroll(-1)
            
    def move_to_corner(self):
        """Moves the screen to the top-left corner smoothly."""
        for _ in range(3):
            pyautogui.mouseDown(self.center_location, button="left")
            pyautogui.moveTo(self.win.left + 5, self.win.top + 5, 0.7)
            pyautogui.mouseUp()

    def go_to_world(self):
        """Moves the player to the world map."""
        self.clicker.wait_til_appear_and_click("screenshots/botLocation/world.png")
        pyautogui.moveTo(self.center_location)
        self.zoom_out()

    def go_to_turf(self):
        """Moves the player to their turf."""
        self.clicker.wait_til_appear_and_click("screenshots/botLocation/turf.png")
        pyautogui.moveTo(self.center_location)
        time.sleep(1)
        
    def detect_and_send_gather(self, level="rss", resources=["food", "wood", "stone", "ore", "gold"]):
        """Sends troops to gather resources."""
        for resource in resources:
            if self.clicker.locate_and_click(image_path=f"screenshots/gather/{level}/{resource}.png", confidence=0.875, region= tuple(x + y for x, y in zip(self.region, (0, 150, 0, 0)))   ):
                print(f"Detecting {resource}...")
                for step in ["screenshots/gather/gather.png", "screenshots/gather/farm.png", "screenshots/gather/deploy.png"]:
                    time.sleep(0.2)
                    self.clicker.locate_and_click(image_path=step, confidence=0.75)

    def auto_gather(self, level="rss", resources=["food", "wood", "stone", "ore", "gold"]):
        """Automatically gathers resources from the world map."""
        self.go_to_world()
        self.clicker.wait_til_appear_and_click(image_path="screenshots/gather/expandView.png", confidence=0.75)
        
        fails = [
            "screenshots/gather/armyLimit.png",
            "screenshots/gather/confirmGatherFailed.png",
            "screenshots/gather/deploy.png",
            "screenshots/gather/reports.png",
        ]

        directions = [
            (self.win.left + self.win.width - 50, self.win.top + self.win.height - 50),
            (self.win.left + 50, self.win.top + 50),
            (self.win.left + 50, self.win.top + self.win.height - 50),
            (self.win.left + self.win.width - 50, self.win.top + 50)
        ]
        
        halt = self.clicker.locate("screenshots/gather/full.png", confidence=0.85)

        start_time = time.time()
        while not halt:
            if self.detect_and_send_gather(level, resources=resources):
                print("Gathered!")
            for direction in random.choices(directions, k=7):
                for _ in range(random.randint(3, 5)):
                    # Safely exit the loop and end the program
                    if keyboard.is_pressed("c"):
                        return
                    
                    pyautogui.moveTo(self.center_location)
                    pyautogui.mouseDown(button="left")
                    pyautogui.moveTo(*direction, 0.7)
                    time.sleep(0.1)
                    pyautogui.mouseUp()
                    time.sleep(0.5)
                    self.detect_and_send_gather(level=level, resources=resources)
                    
                    for fail in fails:
                        if self.clicker.locate(fail, confidence=0.85):
                            time.sleep(0.2)
                            pyautogui.press("esc")
                    
                    full = self.clicker.locate("screenshots/gather/full.png", confidence=0.85)
                    if full or time.time() - start_time > 300:
                        halt = True
                        break
                    time.sleep(0.5)
                
                if halt: 
                    break
        
        self.clicker.locate_and_click("screenshots/gather/shrinkView.png")
        time.sleep(0.5)
        self.go_to_turf()