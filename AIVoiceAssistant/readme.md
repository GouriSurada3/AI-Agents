# Run Local AI Voice Assistant Guide Using Python

This comprehensive guide walks you through building and running a local AI voice assistant using Ollama with the Mistral model, from basic implementation to a full web interface.

---

## Table of Contents

1. [Goal](#goal)
2. [Prerequisites](#prerequisites)
3. [Install Required Python Packages](#install-required-python-packages)
4. [How the AI Assistant Works](#how-the-ai-assistant-works)
5. [Basic AI Voice Assistant](#basic-ai-voice-assistant)
6. [AI Voice Assistant with Streamlit UI](#ai-voice-assistant-with-streamlit-ui)

---

## Goal

Build an AI-powered personal voice assistant that can:

- ✅ **Understand voice commands** - Listen and transcribe spoken words
- ✅ **Respond with natural-sounding speech** - Convert AI responses to audio
- ✅ **Remember past conversations** - Maintain context across interactions
- ✅ **Perform useful tasks** - Answer questions, provide information, and assist with tasks
- ✅ **Run completely offline** - No internet required after setup

---

## Prerequisites

Before starting, ensure you have:

### 1. Ollama and Mistral Model Installed
### 2. Python 3.8 or Higher
### 3. Microphone Access
 ```bash
# On Ubuntu, check audio devices
arecord -l

# Test microphone recording
arecord -d 5 test.wav
aplay test.wav
rm test.wav
```
### 4. Audio Dependencies (Ubuntu/Linux)
```bash
# Install system audio libraries
sudo apt update
sudo apt install -y portaudio19-dev python3-pyaudio espeak ffmpeg

# For better audio quality
sudo apt install -y alsa-utils pulseaudio
```

---

## Install Required Python Packages

### Understanding the Packages

#### **SpeechRecognition**
- **Purpose**: Converts spoken words to text (Speech-to-Text)
- **Features**: 
  - Supports multiple speech recognition engines (Google, Sphinx, etc.)
  - Works with various audio sources (microphone, audio files)
  - Handles noise reduction and audio processing
- **Use Case**: Captures and transcribes user voice commands

#### **pyttsx3**
- **Purpose**: Converts AI responses into speech (Text-to-Speech)
- **Features**:
  - Works completely offline
  - Cross-platform support (Windows, macOS, Linux)
  - Adjustable voice properties (rate, volume, voice)
  - No API keys required
- **Use Case**: Speaks AI responses back to the user

#### **langchain_ollama**
- **Purpose**: Runs Ollama AI locally for response generation
- **Features**:
  - Direct integration with local Ollama models
  - Supports streaming responses
  - Memory and context management
- **Use Case**: Generates intelligent responses using the Mistral model

### Installation

 ```bash
  pip install speechrecognition pyttsx3 langchain_ollama
 ```

 ---

## How the AI Assistant Works

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    AI Voice Assistant Flow                   │
└─────────────────────────────────────────────────────────────┘

1. LISTEN (Speech Recognition)
   ┌──────────────┐
   │  Microphone  │ ──→ Audio Input
   └──────────────┘
          ↓
   ┌──────────────────────┐
   │ SpeechRecognition    │ ──→ Convert speech to text
   │ (Google/Sphinx API)  │
   └──────────────────────┘
          ↓
   "What is the weather today?"

2. PROCESS (AI Response Generation)
   ┌──────────────────────┐
   │  Ollama + Mistral    │ ──→ Generate intelligent response
   │  (Local LLM)         │
   └──────────────────────┘
          ↓
   "The weather today is sunny with a high of 75°F..."

3. SPEAK (Text-to-Speech)
   ┌──────────────────────┐
   │     pyttsx3          │ ──→ Convert text to speech
   │  (TTS Engine)        │
   └──────────────────────┘
          ↓
   ┌──────────────┐
   │   Speakers   │ ──→ Audio Output
   └──────────────┘
```

### Step-by-Step Process

1. **Listens to user voice input** using a microphone
   - Captures audio through the system microphone
   - Filters background noise
   - Detects when user stops speaking

2. **Understands and processes the query** using Speech Recognition
   - Converts audio to text using Google Speech Recognition API
   - Handles multiple languages and accents
   - Returns transcribed text

3. **Uses Ollama LLM to generate intelligent responses**
   - Sends transcribed text to local Mistral model
   - Processes query with context awareness
   - Generates natural language response

4. **Speaks the response back** to the user using Text-to-Speech
   - Converts AI response to audio
   - Adjusts speech rate and volume
   - Plays audio through speakers

5. **Keeps running** until the user says "exit" or "stop"
   - Continuous listening mode
   - Maintains conversation context
   - Graceful shutdown on exit commands

---

## Basic AI Voice Assistant

### Overview

The basic voice assistant provides core functionality with a command-line interface.

### Implementation

Create a Python script called [`ai_voice_assistant.py`](ai_voice_assistant.py).

 ```bash
 # Activate the virtual environment (if using one)
 source venv/bin/activate

 # Run the basic AI voice assistant
 python3 ai_voice_assistant.py
 ```

## AI Voice Assistant with Streamlit UI

### Overview

Build a user-friendly web interface using Streamlit, making the AI voice assistant accessible through a browser with visual feedback.

Create a Python script called [`ai_voice_assistant_ui.py`](ai_voice_assistant_ui.py).

  ```bash
 # Run the AI voice assistant using steamlit
 streamlit ai_voice_assistant_ui.py
 ```