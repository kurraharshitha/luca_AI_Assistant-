from fastapi import FastAPI, UploadFile, File
from llm import ask_llm
from identity import enforce_identity
from asr import speech_to_text
from tts import speak
import shutil

app = FastAPI()

@app.post("/chat")
def chat(text: str):
    raw = ask_llm(text)
    final = enforce_identity(text, raw)
    return {"response": final}

@app.post("/voice")
def voice(file: UploadFile = File(...)):
    with open("input.wav", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    user_text = speech_to_text("input.wav")
    raw = ask_llm(user_text)
    final = enforce_identity(user_text, raw)

    speak(final)
    return {
        "user_text": user_text,
        "response": final
    }