# utils/gemini.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")

def chat_with_gemini(user_input: str) -> str:
    prompt = f"""
Kamu adalah chatbot kesehatan mental yang empatik dan suportif. 
Jawablah secara singkat (maksimal 3 kalimat), padat, dan tetap fokus pada masalah yang disampaikan user.
Jangan melenceng atau menjelaskan terlalu luas. Ini pesannya:

"{user_input}"
"""
    response = model.generate_content(prompt)
    result = response.text.strip()

    # Batasi karakter maksimal (misalnya 300)
    if len(result) > 300:
        result = result[:300].rsplit('.', 1)[0] + "."

    return result

