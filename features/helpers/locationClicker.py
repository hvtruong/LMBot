import cv2
import numpy as np
import mss
import pyautogui
import time

pyautogui.FAILSAFE = False

class LocationClicker():
    def __init__(self, region, offset):
        """
        region = {
            "top": int,
            "left": int,
            "width": int,
            "height": int
        }
        """
        self.region = region
        self.sct = mss.mss()
        self.offset = offset
    
    def click(self, loc):
        pyautogui.click(loc)
        return
       
    def locate(self, image_path, region=None, confidence=0.8):
        print("Locating ", image_path)
        region_x, region_y, region_w, region_h = region or self.region

        # Load template (grayscale)
        template = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        template_w, template_h = template.shape[::-1]
        
        # Grab screenshot of region
        screenshot = self.sct.grab(self.sct.monitors[1])
        img = np.array(screenshot)
        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        roi = gray_img[region_y:region_y + region_h, region_x - self.offset:region_x - self.offset + region_w]
        
        # Template matching
        result = cv2.matchTemplate(roi, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)

        if max_val >= confidence:
            x, y = max_loc
            x += region_x
            y += region_y

            # center of the matched template
            center_x = x + template_w // 2
            center_y = y + template_h // 2

            # convert to absolute screen coords
            abs_x = center_x
            abs_y = center_y

            return (abs_x, abs_y)
        return None

    def wait_til_appear_and_click(self, image_path, region=None, confidence=0.8):
        start_time = time.time()
        while True:
            location = self.locate(image_path, region, confidence)
            if location:
                pyautogui.click(location)
                return True

    def locate_and_click(self, image_path, region=None, confidence=0.8):
        location = self.locate(image_path, region, confidence)
        if location:
            pyautogui.click(location)
        return location
    
    def test_location(self):
        loc = self.locate("./screenshots/target.png")
        pyautogui.moveTo(loc)
        return