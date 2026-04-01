import pyttsx3


def plate_to_speech(item):
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)
    spelled_out = " ".join(item)
    refined_output = (f"Detected number plate: {spelled_out}")
    engine.say(refined_output)
    engine.runAndWait()
    

def note_to_speech(item):
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)
    refined_output = (f"Detected note denomination is: {item}")
    engine.say(refined_output)
    engine.runAndWait()
