# main.py
from fastapi import FastAPI, APIRouter, HTTPException
from pydantic import BaseModel
from utils.gemini import chat_with_gemini
from fastapi.middleware.cors import CORSMiddleware
from fastapi import WebSocket, WebSocketDisconnect

app = FastAPI()

router = APIRouter(prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatInput(BaseModel):
    message: str

@router.post("/chat")
def chat(input: ChatInput):
    try:
        reply = chat_with_gemini(input.message)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
def root():
    return {"message": "Mental Health Chatbot API is running"}

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("🧠 Gemini Mental Health Chatbot Connected.")
    try:
        while True:
            data = await websocket.receive_text()
            reply = chat_with_gemini(data)
            await websocket.send_text(reply)
    except WebSocketDisconnect:
        print("Client disconnected")

app.include_router(router)
