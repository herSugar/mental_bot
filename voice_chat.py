from utils.gemini import chat_with_gemini
from utils.voice_input import listen_to_user
from utils.voice_output import speak_bot_response

def run_voice_chat():
    print("🔁 Mode obrolan suara dimulai. Tekan Ctrl+C untuk berhenti.\n")

    while True:
        user_input = listen_to_user()
        if not user_input:
            continue

        bot_reply = chat_with_gemini(user_input)
        print(f"🤖 Bot: {bot_reply}\n")
        speak_bot_response(bot_reply)

# 👇 Tambahkan baris ini jika belum ada!
if __name__ == "__main__":
    run_voice_chat()
