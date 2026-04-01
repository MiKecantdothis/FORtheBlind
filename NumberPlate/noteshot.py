import cv2
import time
import os
from NoteRecog import RecognizeNote
from NoteRecog import detect_note


def take_noteshot(detected_notes, output_folder):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not access the camera.")
        exit()

# Track the last time a screenshot was taken
    last_capture_time = time.time()
    interval = 2  # seconds

    screenshot_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to grab frame.")
            break

    # Show video feed in real-time
        cv2.imshow("Live Camera", frame)

    # Take screenshot every 'interval' seconds
        current_time = time.time()
        if current_time - last_capture_time >= interval:
            screenshot_path = os.path.join(output_folder, f"screenshot_{screenshot_count}.jpg")
            cv2.imwrite(screenshot_path, frame)
            note = detect_note(screenshot_path)
            if note.strip().lower() == "yes":
                print("Note detected, processing...")
                print(f"Saved: {screenshot_path}")
                note_text = RecognizeNote(screenshot_path)
                print(f"Detected note: {note_text}")
                detected_notes.append(note_text)
                screenshot_count += 1
                last_capture_time = current_time
            elif note.strip().lower() == "no":
                print("No note detected")

    # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()