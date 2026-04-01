# FortheBLINd 👁️🎤

**FortheBLINd** is an assistive technology application designed to aid visually impaired individuals by utilizing computer vision and Generative AI to understand their surroundings and providing real-time audio feedback.

Currently, the application includes two main real-time visual recognition modes:
1. **Number Plate Recognition:** Detects vehicle number plates using OpenCV, reads the plate text using Gemini AI, and speaks the text out loud.
2. **Currency Note Detection:** Identifies the presence of currency notes and audibly announces their exact denomination.

## 🌟 Features
- **Real-Time Video Capture**: Captures live feed from the device's camera for on-the-spot recognition.
- **Advanced Object Detection & Context Analysis**: Utilizes OpenCV Haar cascades and Google's **Gemini 2.0 Flash Lite** AI model for high-accuracy text extraction and object identification.
- **Text-to-Speech (TTS) Integration**: Automatically speaks out the detected number plate or currency note denomination using `pyttsx3`, making it fully accessible for visually impaired users.

## 📁 Project Structure
The source code is primarily housed in the `NumberPlate` directory:
- **`DetectNumberPlate.py`**: Main executable script for real-time number plate detection and TTS announcement.
- **`DetectNote.py`**: Main executable script for real-time currency note denomination detection and TTS announcement.
- **`PlateRecog.py` & `NoteRecog.py`**: Modules handling the image analysis and intelligence logic using the Gemini API.
- **`Screenshot.py` & `noteshot.py`**: Modules responsible for managing the live camera feed, capturing frames at set intervals, and filtering actionable images.
- **`text2speech.py`**: Core TTS module responsible for converting the detected text strings into spoken audio.
- **`functions to use.txt`**: Utility tracking for regular expressions and text parsing helpers to refine AI output formats.

## 🛠️ Prerequisites & Installation

### 1. Requirements
Ensure you have Python installed on your system. Install the necessary dependencies using the provided `requirements.txt`:
```bash
pip install -r NumberPlate/requirements.txt
```

*Required Libraries:*
- `google-genai`
- `opencv-python`
- `Pillow`
- `pyttsx3`
- `python-dotenv`
- `requests`

### 2. API Key Configuration
This project relies on the Google Gemini API. 
1. Obtain an API key from Google AI Studio.
2. Set up your `.env` file inside the `NumberPlate` directory with your `GEMINI_API_KEY` to authenticate the generative requests locally (Currently, keys may be hardcoded, so double-check the project scripts and `.env` file before exposing the repo!). *(Note: Remember to keep your API keys private!)*

### 3. XML Cascades
The number plate detection module uses `haarcascade_russian_plate_number.xml` located in the root directory context to efficiently filter out frames with car plates before processing them through the AI model.

## 🚀 Usage

### 1. Detect Vehicle Number Plates
To start the camera feed and begin recognizing vehicle number plates:
```bash
python NumberPlate/DetectNumberPlate.py
```
*How it works: It captures camera frames every 2 seconds, runs an OpenCV cascade check for a plate, passes positive frames to Gemini for text extraction, and then reads the parsed number plate out loud.*

### 2. Detect Currency Notes
To start the camera feed and begin detecting currency notes:
```bash
python NumberPlate/DetectNote.py
```
*How it works: It captures camera frames periodically, asks Gemini to evaluate if a note is detected in the frame, and if so, extracts the note's exact denomination and announces it out loud.*

## 🤝 Contributing
Contributions, issues, and feature requests are welcome to improve the accessibility, recognition speed, and features of the application!

---
*Built to make the world a more accessible place.*
