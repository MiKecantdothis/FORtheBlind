from google import genai
from PIL import Image
import os
from dotenv import load_dotenv
import re
import cv2

load_dotenv()



def RecognizePlate(image):
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    prompt = "read the number plate from the image and mention only number plate"
    img = Image.open(image)
    response = client.models.generate_content(
        model = "gemini-2.0-flash-lite",
        contents = [img, prompt]
    )
    output = response.text
    
    return output


plate_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_russian_plate_number.xml')
def check_number_plate(image_path):
    """Returns True if a number plate is detected, else False."""
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    plates = plate_cascade.detectMultiScale(gray, 1.1, 4)
    return len(plates) > 0