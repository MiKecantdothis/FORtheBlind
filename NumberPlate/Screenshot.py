import cv2
import time
import os
from PlateRecog import RecognizePlate
from PlateRecog import check_number_plate


def take_screenshot(detected_plates, output_folder):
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
            print(f"Saved: {screenshot_path}")
            if check_number_plate(screenshot_path):
                plate_text = RecognizePlate(screenshot_path)
                print(f"Detected Plate: {plate_text}")
                detected_plates.append(plate_text)
            else:
                print("No number plate detected.")
            screenshot_count += 1
            last_capture_time = current_time

    # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()







def filter_screenshots(folder_path = "C:/Users/Mike/Desktop/Abhimanyu/screenshots"):
    """Keeps only screenshots with detected number plates."""
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip non-image files
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        if check_number_plate(file_path):
            print(f"[KEEP] Plate detected in {filename}")
        else:
            print(f"[DELETE] No plate detected in {filename}")
            os.remove(file_path)

