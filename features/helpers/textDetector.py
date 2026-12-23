import cv2
import numpy as np
import pytesseract
import pyautogui
import time
import re
import mss

class TextDetector:
    def __init__(self, east_model_path, tesseract_cmd=None, conf_threshold=0.5, nms_threshold=0.4, region=(285, 491, 860, 580)):
        self._setup_tesseract(tesseract_cmd)
        self._setup_model(east_model_path, conf_threshold, nms_threshold)
        self.sct = mss.mss()
        self.region = region

    def _setup_tesseract(self, tesseract_cmd):
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    def _setup_model(self, model_path, conf_threshold, nms_threshold):
        self.model = cv2.dnn_TextDetectionModel_EAST(model_path)
        self.model.setConfidenceThreshold(conf_threshold)
        self.model.setNMSThreshold(nms_threshold)

    def detect_text_with_rescaling(self, image):
        orig_H, orig_W = image.shape[:2]
        resized_W = (orig_W // 32) * 32
        resized_H = (orig_H // 32) * 32
        resized_image = cv2.resize(image, (resized_W, resized_H))
        
        self.model.setInputParams(scale=1.0, size=(resized_W, resized_H), mean=(123.68, 116.78, 103.94), swapRB=True)
        boxes, _ = self.model.detect(resized_image)
        
        scale_W = orig_W / resized_W
        scale_H = orig_H / resized_H
        
        return boxes, scale_W, scale_H
    
    def count_seconds_to_quest_refreshed(self, region):
        region = region or self.region
        region = {
            "top": region[1],
            "left": region[0],
            "width": region[2],
            "height": region[3]
        }
        image = self.sct.grab(region)
        image = np.array(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        start_time = time.time()
        boxes, scale_W, scale_H = self.detect_text_with_rescaling(image)
            
        for box in boxes:
            pts = np.array(box, dtype=np.int32)
            x, y, w, h = cv2.boundingRect(pts)
            x = int(x * scale_W)
            y = int(y * scale_H)
            w = int(w * scale_W)
            h = int(h * scale_H)
                
            x = max(0, x)
            y = max(0, y)
            w = min(w, self.region[2] - x)
            h = min(h, self.region[3] - y)
                
            # Crop the detected region
            cropped = image[y:y+h, x:x+w]

            # Use pytesseract to extract text
            config = '--oem 1 --psm 7 -c tessedit_char_whitelist=0123456789:'  # You can adjust PSM for different text structures
            text = pytesseract.image_to_string(cropped, config=config).strip()

            if text:
                # Convert text in "MM:ss" format to seconds
                match = re.match(r"(\d{1,2}):(\d{2})", text)
                if match:
                    minutes = int(match.group(1))
                    seconds = int(match.group(2))
                    total_seconds = minutes * 60 + seconds
                    
                    waiting_time = total_seconds - (time.time() - start_time) + 2
                    return waiting_time if waiting_time > 0 else 0
            
        return 0  # Return 0 if no valid time is found
    
    def detect_name(self, name):
            image = self.sct.grab(self.region)
            image = np.array(image)
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            boxes, scale_W, scale_H = self.detect_text_with_rescaling(image)
                
            for box in boxes:
                pts = np.array(box, dtype=np.int32)
                x, y, w, h = cv2.boundingRect(pts)
                x = int(x * scale_W)
                y = int(y * scale_H)
                w = int(w * scale_W)
                h = int(h * scale_H)
                    
                x = max(0, x)
                y = max(0, y)
                w = min(w, self.region[2] - x)
                h = min(h, self.region[3] - y)
                    
                # Crop the detected region
                cropped = image[y:y+h, x:x+w]
    
                # Use pytesseract to extract text
                config = '--oem 1 --psm 7 -c tessedit_char_whitelist=0123456789:'  # You can adjust PSM for different text structures
                text = pytesseract.image_to_string(cropped, config=config).strip()
                print(text)
                if text == name:
                    print("found it!")
                    return True
                
            return False

    def run(self):
        image = pyautogui.screenshot(region=self.region)
        image = np.array(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        boxes, _, _ = self.detect_text_with_rescaling(image)
        for box in boxes:
            print(f"Detected box: {box}")
            x, y, w, h = box
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
            pyautogui.moveTo(self.region[0]+x + w // 2, self.region[1]+y + h // 2)
            time.sleep(1)
        cv2.imshow('Detected Text', image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

if __name__ == "__main__":
    detector = TextDetector(
        east_model_path='features/helpers/frozen_east_text_detection.pb',
        tesseract_cmd=r'D:\Program Files\Tesseract-OCR\tesseract.exe',
        region=(285, 491, 860, 580)
    )

    detector.run()