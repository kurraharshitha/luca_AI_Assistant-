from mic import record_audio
from asr import speech_to_text
from llm import ask_llm
from identity import enforce_identity
from tts import speak

def voice_chat():
    while True:
        record_audio()
        user_text = speech_to_text()

        if "exit" in user_text.lower():
            speak("Goodbye")
            break

        print("You:", user_text)

        raw_response = ask_llm(user_text)
        final_response = enforce_identity(user_text, raw_response)

        print("LUCA:", final_response)
        speak(final_response)

if __name__ == "__main__":
    print("🎤 LUCA Voice Assistant")
    voice_chat()