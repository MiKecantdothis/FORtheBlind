import cv2
import time
import os
from noteshot import take_noteshot
from text2speech import note_to_speech


output_folder = "C:/Users/Mike/Desktop/Abhimanyu/notes_realtime"
os.makedirs(output_folder, exist_ok=True)

def main():
    detected_notes = []
    take_noteshot(detected_notes, output_folder)
    for item in detected_notes:
        note_to_speech(item)



if __name__ == "__main__":
    main()









