import pyautogui
import time
import random
import keyboard
from features.helpers.textDetector import TextDetector

class CastleFinder():
    def __init__(self, win, region, center_location, clicker):
        self.win = win
        self.region = region
        self.center_location = center_location
        self.clicker = clicker
        
    def detect_name(self, name):
        textDectector = TextDetector(
            east_model_path='./features./helpers./frozen_east_text_detection.pb',
            tesseract_cmd=r'D:\Program Files\Tesseract-OCR\tesseract.exe',
            region=self.region
        )
        
        return textDectector.detect_name(name)

    def auto_locate_castle(self, name):

        directions = [
            (self.win.left + 50, self.win.top + self.win.height/2),
            (self.win.left + self.win.width - 50, self.win.top + self.win.height/2),
            (self.win.left + self.win.width/2, self.win.top + 50),
            (self.win.left + self.win.width/2, self.win.top + self.win.height - 50)
        ]
        
        moveRight, moveLeft, moveDown, moveUp = directions
        directions = [moveLeft, moveRight]
        i = 0
        for _ in range(200):
            i += 1
            direction = directions[i%2]
            for _ in range(72):
                pyautogui.moveTo(self.center_location)
                pyautogui.mouseDown(button="left")
                pyautogui.moveTo(*direction, 0.7)
                time.sleep(0.1)
                pyautogui.mouseUp()
                time.sleep(0.4)
                    
                if self.detect_name(name):
                    return
            
            pyautogui.moveTo(self.center_location)
            pyautogui.mouseDown(button="left")
            pyautogui.moveTo(*moveDown, 0.7)
            time.sleep(0.1)
            pyautogui.mouseUp()
            time.sleep(0.4)