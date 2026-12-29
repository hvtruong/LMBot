import cv2
import numpy as np
import mss
import time
import pyautogui

"""Fail-safe disabled to prevent halting the bot due to latency."""
pyautogui.useImageNotFoundException(False)
pyautogui.FAILSAFE=False

# Load the image you want to find
template = cv2.imread("screenshots/target.png", cv2.IMREAD_GRAYSCALE)
w, h = template.shape[::-1]

with mss.mss() as sct:
    monitor = sct.monitors[1]

    for _ in range(10):  # simulate real usage loop
        start = time.time()

        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)
        
        if max_val >= 0.8:
            x, y = max_loc

            # center of the matched template
            center_x = x + w // 2 + 1920
            center_y = y + h // 2

            # convert to absolute screen coords
            abs_x = center_x
            abs_y = center_y

# time_2 = time.time()
# while True:
#     print(pyautogui.position())