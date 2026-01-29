import whisper

model = whisper.load_model("base")

def speech_to_text(audio_file="input.wav"):
    print("🧠 Transcribing...")
    result = model.transcribe(audio_file)
    return result["text"]