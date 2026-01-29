
#  LUCA – Voice Assistant from 10X Technologies

##  Project Overview

**LUCA** is a simple **voice-enabled AI assistant** built using **open-source models only**.  
It supports both **text** and **voice** interaction and runs completely **locally**.


## 🎯 Objective

This project demonstrates:
- Use of an **open-source Large Language Model (LLM)**
- Integration of **Speech-to-Text (ASR)**
- Integration of **Text-to-Speech (TTS)**
- Proper **AI system design**
- Identity handling **without using system prompts**


## 🧠 How LUCA Works
User (Voice/Text)
↓
Speech-to-Text (Whisper) [Voice only]
↓
LLM (Gemma 3 – via Ollama)
↓
Identity Logic
↓
Text-to-Speech (pyttsx3)
↓
LUCA Response (Voice/Text)



##  Technologies Used

- **LLM**: Gemma 3 (1B) – Open-source
- **LLM Runtime**: Ollama (local deployment)
- **ASR**: Whisper
- **TTS**: pyttsx3
- **Programming Language**: Python


## 🆔 Identity Handling

LUCA identifies itself as:

**“I am LUCA, a voice assistant developed by 10X Technologies.”**

This identity is enforced using **code-level logic**, not system instructions or system prompts, as required in the task.


## 📁 Project Structure
luca_ai_assistant/
├── main.py # Main program (voice mode)
├── llm.py # LLM communication logic
├── identity.py # Identity enforcement
├── mic.py # Microphone recording
├── asr.py # Speech-to-text (Whisper)
├── tts.py # Text-to-speech
└── README.md

