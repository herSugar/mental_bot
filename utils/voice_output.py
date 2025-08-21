import pyttsx3

def speak_bot_response(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)  # Kecepatan bicara
    engine.setProperty('volume', 1)  # Volume maksimum

    # Jika ingin bahasa Indonesia (tergantung dukungan OS)
    voices = engine.getProperty('voices')
    for voice in voices:
        if "indonesia" in voice.name.lower() or "id" in voice.id.lower():
            engine.setProperty('voice', voice.id)
            break

    engine.say(text)
    engine.runAndWait()
