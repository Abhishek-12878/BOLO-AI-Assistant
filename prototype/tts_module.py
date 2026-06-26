from gtts import gTTS
import pygame
import uuid
import os
import time

AUDIO_DIR = "prototype/audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

pygame.mixer.init()

def text_to_speech(text):
    filename = f"{AUDIO_DIR}/ai_voice_{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang="hi")
    tts.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.unload()
    os.remove(filename)
