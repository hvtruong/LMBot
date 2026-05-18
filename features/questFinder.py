import time
import pyautogui
from features.helpers.textDetector import TextDetector

W = 860
H = 580

quest_card_W = 157
quest_card_H = 236

class QuestFinder:
    def __init__(self, win, region, locationClicker):
        self.win = win
        self.region = region
        self.clicker = locationClicker
        
    def auto_find_quest(self, quests_200=["550"], quests_120=["330"]):
            """Finds and starts a specified quest."""
            self.win.activate()
            time.sleep(0.5)
            
            quest_200_found, quest_120_found = False, False

            # Get the region window
            region_path = "./screenshots/GF/regionStart.png"
            region_location = self.clicker.locate(region_path, confidence=0.95)

            x, y, w, h = (region_location[0], region_location[1] + 50, W, H)
            quest_region = (x, y, w, h)
            
            # 
            textDectector = TextDetector(
                east_model_path='./features./helpers./frozen_east_text_detection.pb',
                tesseract_cmd=r'D:\Program Files\Tesseract-OCR\tesseract.exe',
                region=quest_region
            )
            
            mouse_position_path = "./screenshots/GF/mousePosition.png"
            mousePostion = self.clicker.locate(mouse_position_path, confidence=0.8)
            
            card_200_loc = self.clicker.locate(image_path="./screenshots/GF/200%.png", confidence=0.8)
            if card_200_loc == None:
                card_200_loc = self.clicker.locate(image_path="./screenshots/GF/200.png", confidence=0.8)
            card_120_loc = self.clicker.locate(image_path="./screenshots/GF/120%.png", confidence=0.8)
            if card_120_loc == None:
                card_120_loc = self.clicker.locate(image_path="./screenshots/GF/120.png", confidence=0.8)
                
            while not (quest_200_found and quest_120_found):
                
                if not quest_200_found:
                    time.sleep(0.5)
                    pyautogui.click(card_200_loc)
                    pyautogui.moveTo(mousePostion)
                    card_region = (card_200_loc[0], card_200_loc[1], quest_card_W, quest_card_H)
                    time_til_refesh = textDectector.count_seconds_to_quest_refreshed(region=card_region)
                    time.sleep(time_til_refesh)
                    
                    for quest in quests_200:
                        if self.clicker.locate(f"./screenshots/GF/{quest}.png", region=card_region, confidence=0.98):
                            quest_200_found = True
                            break
                        else:
                            self.clicker.locate_and_click(f"./screenshots/GF/delete.png", region=quest_region, confidence=0.9)
                
                if not quest_120_found:
                    time.sleep(0.5)
                    pyautogui.click(card_120_loc)
                    pyautogui.moveTo(mousePostion)
                    card_region = (card_120_loc[0], card_120_loc[1], quest_card_W, quest_card_H)
                    time_til_refesh = textDectector.count_seconds_to_quest_refreshed(region=card_region)
                    time.sleep(time_til_refesh)
                     
                    for quest in quests_120:
                        if self.clicker.locate(f"./screenshots/GF/{quest}.png", region=card_region, confidence=0.98):
                            quest_120_found = True
                            break
                        else:
                            self.clicker.locate_and_click(f"./screenshots/GF/delete.png", region=quest_region, confidence=0.9)

            pyautogui.press("esc")
            time.sleep(0.5)
            pyautogui.press("esc")