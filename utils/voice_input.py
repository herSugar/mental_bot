# utils/voice_input.py

import speech_recognition as sr

def listen_to_user():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Silakan bicara...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="id-ID")
        print(f"🗣️ Kamu bilang: {text}")
        return text
    except sr.UnknownValueError:
        print("😕 Maaf, suara tidak dikenali.")
        return ""
    except sr.RequestError:
        print("⚠️ Gagal terhubung ke layanan Google.")
        return ""
