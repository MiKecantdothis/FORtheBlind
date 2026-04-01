from google import genai
from PIL import Image
import os
from dotenv import load_dotenv
import re
import cv2

load_dotenv()

def RecognizeNote(image):
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    prompt = "Only mention the denomination of the note in the image, do not mention the currency. For example, if the image contains a 100 rupee note, just say 100."
    img = Image.open(image)
    response = client.models.generate_content(
        model = "gemini-2.0-flash-lite",
        contents = [img, prompt]
    )
    output = response.text
    return output


def detect_note(image):
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    prompt = "answer yes if the image contains a note, otherwise answer no"
    img = Image.open(image)
    response = client.models.generate_content(
        model = "gemini-2.0-flash-lite",
        contents = [img, prompt]
    )
    output = response.text
    return output
