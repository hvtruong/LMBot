import pyautogui
import time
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
        time.sleep(1)
        self.clicker.wait_til_appear_and_click("screenshots/botLocation/world.png")
        pyautogui.moveTo(self.center_location)
        self.zoom_out()

    def go_to_turf(self):
        """Moves the player to their turf."""
        self.clicker.wait_til_appear_and_click("screenshots/gather/shrinkView.png")
        time.sleep(0.5)
        self.clicker.wait_til_appear_and_click("screenshots/botLocation/turf.png")
        pyautogui.moveTo(self.center_location)
        time.sleep(1)
        
    def detect_and_send_gather(self, level="rss", resources=["food", "wood", "stone", "ore", "gold"]):
        """Sends troops to gather resources."""
        for resource in resources:
            if self.clicker.locate_and_click(image_path=f"screenshots/gather/{level}/{resource}.png", confidence=0.88, region= tuple(x + y for x, y in zip(self.region, (0, 150, 0, 0)))   ):
                print(f"Detecting {resource}...")
                for step in ["screenshots/gather/gather.png", "screenshots/gather/farm.png", "screenshots/gather/deploy.png"]:
                    time.sleep(0.2)
                    self.clicker.locate_and_click(image_path=step, confidence=0.75)
                    time.sleep(0.2)

    def auto_gather(self, level="rss"):
        """Automatically gathers resources from the world map."""
        if level == "energon":
            resources = ["energon"]
        elif level == "gems":
            resources = ["gems"]
        else:
            resources=["food", "wood", "stone", "ore", "gold"]
        self.go_to_world()
        self.clicker.wait_til_appear_and_click(image_path="screenshots/gather/expandView.png", confidence=0.75)
        
        fails = [
            "screenshots/gather/armyLimit.png",
            "screenshots/gather/confirmGatherFailed.png",
            "screenshots/gather/deploy.png",
            "screenshots/gather/reports.png",
            "screenshots/darkness/battlefieldFail.png"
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
        self.go_to_turf()

    def detect_and_send_hunt(self, monsters):
        for monster in monsters:
            if self.clicker.locate_and_click(image_path=f"screenshots/monsters/{monster}.png", confidence=0.75, region= tuple(x + y for x, y in zip(self.region, (0, 150, 0, 0)))   ):
                print(f"Detecting {monster}...")
                for step in ["screenshots/monsters/monsterhunt1.png", "screenshots/monsters/monsterhunt2.png"]:
                    time.sleep(0.2)
                    self.clicker.locate_and_click(image_path=step, confidence=0.75)
    
    def auto_hunt(self, monsters):
        """Automatically gathers resources from the world map."""
        self.go_to_world()
        self.clicker.wait_til_appear_and_click(image_path="screenshots/gather/expandView.png", confidence=0.75)

        fails = ["screenshots/gather/reports.png", "screenshots/monsters/shareLoc.png"]

        directions = [
            (self.win.left + self.win.width - 50, self.win.top + self.win.height - 50),
            (self.win.left + 50, self.win.top + 50),
            (self.win.left + 50, self.win.top + self.win.height - 50),
            (self.win.left + self.win.width - 50, self.win.top + 50)
        ]

        while True and not keyboard.is_pressed("c"):
            if self.detect_and_send_hunt(monsters):
                print("Hunted!")
            for direction in random.choices(directions, k=15):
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
                    self.detect_and_send_hunt(monsters)
                    time.sleep(0.2)
                    for fail in fails:
                        if self.clicker.locate(fail, confidence=0.85):
                            time.sleep(0.2)
                            pyautogui.press("esc")
                            time.sleep(1)
                            
    def detect_and_send_army_to_darkness(self, darknesses=["41", "42"], armyFill="screenshots/darkness/troopBarCav.png"):
        steps = ["screenshots/darkness/attack.png",
                 "screenshots/darkness/farm.png",
                 "screenshots/darkness/apply.png",
                 "screenshots/darkness/autoSelect1.png",
                 "screenshots/darkness/autoSelect2.png",
                 armyFill,
                 "screenshots/darkness/deploy.png",
                 ]
        for darkness in darknesses:
            if self.clicker.locate_and_click(image_path=f"screenshots/darkness/{darkness}.png", confidence=0.95, region= tuple(x + y for x, y in zip(self.region, (0, 150, 0, 0)))   ):
                print(f"Detecting {darkness}...")
                for step in steps:
                    time.sleep(0.35)
                    self.clicker.locate_and_click(image_path=step, confidence=0.9)
                        
    def auto_attack_darkness(self, darknesses=["41", "42"]):
            """Automatically gathers resources from the world map."""
            self.go_to_world()
            self.clicker.wait_til_appear_and_click(image_path="screenshots/gather/expandView.png", confidence=0.75)
            
            armyFill = ["screenshots/darkness/troopBarInf.png", "screenshots/darkness/troopBarRange.png", "screenshots/darkness/troopBarCav.png"]
    
            fails = [
                        "screenshots/gather/armyLimit.png",
                        "screenshots/gather/confirmGatherFailed.png",
                        "screenshots/gather/deploy.png",
                        "screenshots/gather/reports.png",
                        "screenshots/darkness/battlefieldFail.png"
                    ]
            
            directions = [
                (self.win.left + self.win.width - 50, self.win.top + self.win.height - 50),
                (self.win.left + 50, self.win.top + 50),
                (self.win.left + 50, self.win.top + self.win.height - 50),
                (self.win.left + self.win.width - 50, self.win.top + 50)
            ]
            
            halt = self.clicker.locate("screenshots/gather/full.png", confidence=0.85)
    
            while not halt and not keyboard.is_pressed("c"):
                if self.detect_and_send_army_to_darkness(darknesses, armyFill = armyFill[0]):
                    print("Sent!")
                for direction in random.choices(directions, k=15):
                    for i in range(random.randint(3, 5)):
                        # Safely exit the loop and end the program
                        if keyboard.is_pressed("c"):
                            return
                        
                        pyautogui.moveTo(self.center_location)
                        pyautogui.mouseDown(button="left")
                        pyautogui.moveTo(*direction, 0.7)
                        time.sleep(0.1)
                        pyautogui.mouseUp()
                        time.sleep(0.5)
                        self.detect_and_send_army_to_darkness(darknesses, armyFill = armyFill[i-3])
                        time.sleep(0.2)
                        for fail in fails:
                            if self.clicker.locate(fail, confidence=0.85):
                                time.sleep(0.2)
                                pyautogui.press("esc")
                                
                        full = self.clicker.locate("screenshots/gather/full.png", confidence=0.85)
                        if full:
                            halt = True
                            break
                        
                    if halt: break
            
            self.go_to_turf()