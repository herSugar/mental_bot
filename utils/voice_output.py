# utils/voice_output.py

import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs import stream

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVEN_API_KEY"))

VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # ID suara "Rachel"

def speak_bot_response(text):
    try:
        # Tanpa stream=True
        audio_stream = client.text_to_speech.convert(
            text=text,
            model_id="eleven_multilingual_v2",
            voice_id=VOICE_ID
        )

        # Diputar secara terpisah
        stream(audio_stream)

    except Exception as e:
        print(f"⚠️ Gagal menghasilkan suara: {e}")
