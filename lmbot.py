import keyboard
from features.controlProcess import ProcessController
from features.helpers.locationClicker import LocationClicker
from features.gather import GatherController
from features.switchFrontline import FrontlineSwitcher
from features.questFinder import QuestFinder
from features.features import *
from features.features import CommonFeatures

"""Screen resolutions and latency time when bot changes locations"""
transition_time = 1

"""God class Bot, run on compositions from feature classes"""
class LMBot:
    def __init__(self, processController, locationClicker, gatherController, frontlineSwitcher, questFinder, commonFeatures):
        self.processController = processController
        self.clicker = locationClicker
        self.gatherer = gatherController
        self.frontlineSwitcher = frontlineSwitcher
        self.questFinder = questFinder
        self.commonFeatures = commonFeatures
        
        # Restart if the window is not found
        if not self.processController.get_window():
            self.processController.run_lords_mobile()

    def setup_main_screen(self):
        """Sets up the main screen for the bot."""
        self.win.activate()
        self.go_to_turf()
        self.zoom_out()
        self.move_to_corner()

    def run(self):
        # self.setup_main_screen()
        print("Bot running...")
            
        while True and not keyboard.is_pressed("c"):
            # if self.locate_and_click("screenshots/quitGame.png", confidence=0.85) or not pygetwindow.getWindowsWithTitle(self.window_title):
            #     while (pygetwindow.getWindowsWithTitle(self.window_title)):
            #         continue
            #     self.run_lords_mobile()
            #     self.setup_main_screen()
            # else:
            #     self.win.activate()
            
            self.processController.get_window().activate()
            
            # if (not self.clicker.locate("screenshots/gather/full.png", confidence=0.875)):
            #     print("Gathering...")
            #     self.gatherer.auto_gather(level="level5", resources=["food", "wood", "stone", "ore", "gold"])
            
            # self.questFinder.auto_find_quest(quests_200=["550"], quests_120=["330"])
            # self.frontlineSwitcher.switchFrontline(switchTime=300)
            # self.auto_shield()
            # self.auto_open_chest()
            # self.auto_help()
            # self.commonFeatures.spam_attack()
            # self.commonFeatures.burn_der()
            # self.commonFeatures.farm()
            for _ in range(17):
                self.commonFeatures.hell_building()
            break

if __name__ == "__main__":
    offset = 0
    
    processController = ProcessController()
    window = processController.get_window()
    window_region = processController.get_region()
    window_center_location = processController.get_center_location()
    
    locationClicker = LocationClicker(window_region, offset)
    gatherController = GatherController(window, window_region, window_center_location, locationClicker)
    frontlineSwitcher = FrontlineSwitcher(locationClicker)
    questFinder = QuestFinder(window, window_region, locationClicker)
    commonFeatures = CommonFeatures(locationClicker)
    
    bot = LMBot(processController, locationClicker, gatherController, frontlineSwitcher, questFinder, commonFeatures)
    bot.run()