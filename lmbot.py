import keyboard
from features.controlProcess import ProcessController
from features.helpers.locationClicker import LocationClicker
from features.gather import GatherController
from features.switchFrontline import FrontlineSwitcher
from features.questFinder import QuestFinder
from features.castleFinder import CastleFinder
from features.features import *
from features.features import CommonFeatures

"""Screen resolutions and latency time when bot changes locations"""
transition_time = 1

"""God class Bot, run on compositions from feature classes"""
class LMBot:
    def __init__(self, processController, locationClicker, gatherController, frontlineSwitcher, questFinder, castleFinder, commonFeatures):
        self.processController = processController
        self.clicker = locationClicker
        self.gatherer = gatherController
        self.frontlineSwitcher = frontlineSwitcher
        self.questFinder = questFinder
        self.castleFinder = castleFinder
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
            
            # if self.clicker.locate("screenshots/gather/full.png", confidence=0.875) is None:
            #     print("Gathering...")
            #     self.gatherer.auto_gather(level="level5")
            # self.gatherer.auto_attack_darkness(darknesses=["dn"])
            
            self.questFinder.auto_find_quest(quests_200=["550"], quests_120=["270"])
            # self.frontlineSwitcher.switchFrontline(switchTime=300)
            # self.auto_shield()
            self.commonFeatures.auto_open_chest()
            self.commonFeatures.auto_help()
            # self.commonFeatures.spam_attack()
            # self.commonFeatures.burn_der()
            # self.commonFeatures.farm()
            # for _ in range(36):
            #     self.commonFeatures.hell_building()
            # break
            # for _ in range(57):
            #     self.commonFeatures.hell_building_no_help()
            # break
            # while True:
            #     self.commonFeatures.auto_open_chest()
            #     self.commonFeatures.auto_help()
            # self.gatherer.auto_hunt(monsters=["food1", "food2"])
            # self.castleFinder.auto_locate_castle(name="[Dnd]HZT Nicolas")
            # break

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
    castleFinder = CastleFinder(window, window_region, window_center_location, locationClicker)
    commonFeatures = CommonFeatures(locationClicker)
    
    bot = LMBot(processController, locationClicker, gatherController, frontlineSwitcher, questFinder, castleFinder, commonFeatures)
    bot.run()