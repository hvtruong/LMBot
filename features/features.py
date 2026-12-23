import time
import pyautogui

class CommonFeatures():
    def __init__(self, clicker):
        self.clicker = clicker

    def auto_open_chest(self):
        """Opens chests automatically if found."""
        if self.clicker.locate_and_click("./screenshots/chest/openedChest.png") or self.clicker.locate_and_click("./screenshots/chest/openedChest5x.png"):
            time.sleep(0.3)
            if self.clicker.locate_and_click("./screenshots/chest/claim.png"):
                time.sleep(0.5)
            time.sleep(3)

    def auto_help(self):
        self.clicker.locate_and_click("./screenshots/help/helpIcon.png") or self.clicker.locate_and_click("./screenshots/help/helpIcon2.png") or self.clicker.locate_and_click("./screenshots/help/helpIcon3.png")

    def auto_complete_hell_buiding(self):
            """Completes Hell Building if available."""
            steps = [
                "screenshots/gather/armyLimit.png",
                "screenshots/gather/confirmGatherFailed.png",
                "screenshots/gather/deploy.png",
                "screenshots/gather/reports.png",
            ]
            
            # First step of building
            
            # Process the same for 16 times
            for _ in range(16):
                for step in steps:
                    if self.clicker.locate_and_click(step, confidence=0.825, click=False):
                        time.sleep(0.8)
                
                # Click on the building to complete it
                if not self.clicker.locate_and_click("screenshots/hellBuilding/building.png"):
                    print("No Hell Building available.")
                    return

            # Last step of building
            
            # steps_1 = [
            #     "screenshots/chaosBuilding/buildIcon.png",
            #     "screenshots/chaosBuilding/buildInfirmary.png",
            #     "screenshots/chaosBuilding/agreeBuilding.png",
            #     "screenshots/chaosBuilding/freeComplete.png"
            # ]
            
            # steps_2 = [
            #     "screenshots/chaosBuilding/upgrade.png",
            #     "screenshots/chaosBuilding/confirmUpgrade.png",
            #     "screenshots/chaosBuilding/Free.png",
            # ]
            # permanentCoordinate = (0, 0)
            # for i in range(16):
            #     print(i)
            #     if i == 0:
            #         for step in steps_1:
            #             coordinate = self.self.clicker.locate_and_click(step, confidence=0.85)
            #             while (step == "screenshots/chaosBuilding/freeComplete.png" and coordinate == (0, 0)):
            #                 coordinate = self.self.clicker.locate_and_click(step, confidence=0.85)
            #             if step == "screenshots/chaosBuilding/freeComplete.png":
            #                 # Move permanentCoordinate down 5 pixels
            #                 permanentCoordinate = (coordinate[0], coordinate[1] + 50)
            #             time.sleep(0.3)
                
            #     time.sleep(0.2)
            #     pyautogui.leftClick(permanentCoordinate)
            #     time.sleep(0.2)
            #     for step in steps_2:
            #         coordinate = self.self.clicker.locate_and_click(step, confidence=0.85)
            #         while (step == "screenshots/chaosBuilding/freeComplete.png" and coordinate == (0, 0)):
            #             coordinate = self.self.clicker.locate_and_click(step, confidence=0.85)
            #         time.sleep(0.3)

    def auto_shield(self):
        """Activates shield if not already active."""
        if self.clicker.locate_and_click("./screenshots/shield/mainScreenIcon.png", click=False):
            time.sleep(1)
            if not self.clicker.locate_and_click("./screenshots/shield/shield.png", click=False):
                while self.clicker.locate_and_click("./screenshots/shield/fury.png"):
                    time.sleep(5)

                if self.clicker.locate_and_click("./screenshots/shield/shield.png"):
                        return
                    
                if self.clicker.locate_and_click("./screenshots/shield/bag.png"):
                    if not self.clicker.locate_and_click("./screenshots/shield/combat.png"):
                        self.clicker.locate_and_click("./screenshots/shield/combat2.png")

                    if self.clicker.locate_and_click("./screenshots/shield/use.png"):
                        time.sleep(0.5)
                        pyautogui.press("esc")

    def hell_building(self):
        timeUpgrade = "screenshots/hellBuilding/timedUpgrade.png"
        help = "screenshots/hellBuilding/help.png"
        steps = [
            "screenshots/hellBuilding/buildIcon.png",
            "screenshots/hellBuilding/manor.png",
            "screenshots/hellBuilding/agreeBuilding.png",
            "screenshots/hellBuilding/manor1.png",
            "screenshots/hellBuilding/upgrade.png",
            "screenshots/hellBuilding/freeUpgrade.png",
            "screenshots/hellBuilding/X.png",
            "screenshots/hellBuilding/demolish.png",
            "screenshots/hellBuilding/useGem.png",
            "screenshots/hellBuilding/yes.png"
        ]
        for step in steps:
            if step == "screenshots/hellBuilding/freeUpgrade.png":
                time.sleep(0.2)
                loc = self.clicker.locate(step)
                while self.clicker.locate(timeUpgrade, confidence=0.95) is None:
                    self.clicker.click(loc)
                time.sleep(0.2)
                timeUpgradeLoc = self.clicker.locate(timeUpgrade)
                helpLoc = self.clicker.locate(help)
                if timeUpgradeLoc is not None:
                    self.clicker.click(timeUpgradeLoc)
                    time.sleep(0.1)
                    self.clicker.wait_til_appear_and_click(help)
                elif helpLoc is not None:
                    self.clicker.click(helpLoc)
            else:
                if step == "screenshots/hellBuilding/demolish.png":
                    time.sleep(1)
                if not self.clicker.wait_til_appear_and_click(step):
                    while self.clicker.locate_and_click(img_path="screenshots/hellBuilding/buyAndUseGemNoShadow.png") is None and self.clicker.locate_and_click(img_path="screenshots/hellBuilding/useGem.png") is None:
                        continue
            time.sleep(0.2)
            
    def hell_building_no_help(self, autoRss=False):
        timeUpgrade = "screenshots/hellBuilding/timedUpgrade.png"
        help = "screenshots/hellBuilding/help.png"
        cancel = "screenshots/hellBuilding/cancel.png"
        speedUpIcon = "screenshots/hellBuilding/speedUpIcon.png"
        steps = [
            "screenshots/hellBuilding/buildIcon.png",
            "screenshots/hellBuilding/manor.png",
            "screenshots/hellBuilding/agreeBuilding.png",
            "screenshots/hellBuilding/manor1.png",
            "screenshots/hellBuilding/upgrade.png",
            "screenshots/hellBuilding/freeUpgrade.png",
            "screenshots/hellBuilding/X.png",
            "screenshots/hellBuilding/demolish.png",
            "screenshots/hellBuilding/buyAndUseGemNoShadow.png",
            "screenshots/hellBuilding/yes.png"
        ]
        for step in steps:
            if step == "screenshots/hellBuilding/freeUpgrade.png":
                time.sleep(0.2)
                loc = self.clicker.locate(step)
                while self.clicker.locate(timeUpgrade, confidence=0.95) is None:
                    self.clicker.click(loc)
                time.sleep(0.2)
                speedUpIconLoc = self.clicker.locate(speedUpIcon)
                timeUpgradeLoc = self.clicker.locate(timeUpgrade)
                helpLoc = self.clicker.locate(help)
                
                if speedUpIconLoc is not None:
                    pyautogui.press('esc')
                    time.sleep(0.2)
                
                if timeUpgradeLoc is not None:
                    continue
                elif helpLoc is not None:
                    self.clicker.click(cancel)
                    time.sleep(0.2)
                    self.clicker.wait_til_appear_and_click("screenshots/hellBuilding/yes.png")
                    time.sleep(0.2)
            elif step == "screenshots/hellBuilding/X.png":
                pyautogui.press('esc')
            else:
                self.clicker.wait_til_appear_and_click(step)
            time.sleep(0.2)

    def spam_attack(self):
        steps = [
            "screenshots/spam/zizi.png",
            "screenshots/spam/attack.png",
            "screenshots/spam/farm.png",
            "screenshots/spam/deploy.png",
            "screenshots/spam/zizi_coor.png"
        ]
        for step in steps:
            self.clicker.wait_til_appear_and_click(step)

    def send_food(self):
        steps = [
            "screenshots/sendFood/der.png",
            "screenshots/sendFood/sendrss.png",
            "screenshots/sendFood/supply.png",
            "screenshots/sendFood/confirm.png",
            "screenshots/sendFood/coor.png"
        ]
        i = 0
        while True:
            for step in steps:
                self.clicker.wait_til_appear_and_click(step)
            i += 1
            if i == 5:
                time.sleep(9.5)
                break

    def burn_der(self):
        steps = [
            "screenshots/spam/der.png",
            "screenshots/spam/attack.png",
            "screenshots/spam/farm.png",
            "screenshots/spam/deploy.png",
            "screenshots/spam/der_coor.png"
        ]
        for step in steps:
            self.clicker.wait_til_appear_and_click(step)

    def farm(self):
        steps = [
            "screenshots/spam/coor.png",
            "screenshots/spam/attack.png",
            "screenshots/spam/auto_select.png",
            "screenshots/spam/auto_assemble.png",
            "screenshots/spam/deploy.png",
            "screenshots/spam/burn_cor.png"
        ]
        i = 0
        while True:
            for step in steps:
                self.clicker.wait_til_appear_and_click(step)
            i += 1
            if i == 8:
                time.sleep(3)
                break