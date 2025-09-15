from elevenlabs.client import ElevenLabs
from elevenlabs import stream
import os
from dotenv import load_dotenv

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVEN_API_KEY"))

audio_stream = client.text_to_speech.convert(
    text="Halo! Kamu sudah luar biasa bertahan sejauh ini.",
    model_id="eleven_multilingual_v2",
    voice_id="EXAVITQu4vr4xnSDxMaL"
)

stream(audio_stream)
