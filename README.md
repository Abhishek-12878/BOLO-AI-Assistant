 BOLO: Multilingual Domain-Aware Conversational Assistant
Overview

BOLO is an AI-powered multilingual conversational assistant developed to improve accessible communication. It supports multiple Indian languages, detects the user's query domain, generates context-aware responses using a Large Language Model, converts responses into speech, and logs conversations for research purposes.

Features
 Multilingual Support
 Domain-Aware AI Responses
 Groq + LLaMA 3.1 Integration
 Text-to-Speech
 Modern CustomTkinter GUI
 Automatic CSV Dataset Generation
 Domain-wise Conversation Logging
Technologies Used
Python
CustomTkinter
Groq API
LLaMA 3.1
gTTS
CSV
NLP
Project Structure
prototype/
│
├── gui_app.py
├── main.py
├── llm_module.py
├── stt_module.py
├── tts_module.py
├── logger.py
├── domain_detector.py
├── data/
└── audio/
Future Enhancements
Voice Input
Sign Language Avatar
Gesture Recognition
Mobile Application
Offline LLM