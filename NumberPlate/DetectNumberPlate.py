import cv2
import time
import os
from Screenshot import take_screenshot
from text2speech import plate_to_speech


output_folder = "C:/Users/Mike/Desktop/Abhimanyu/screenshots_realtime"
os.makedirs(output_folder, exist_ok=True)

def main():
    detected_plates = []
    take_screenshot(detected_plates, output_folder)
    for item in detected_plates:
        plate_to_speech(item)



if __name__ == "__main__":
    main()









