from gtts import gTTS
import os

text_file = "./dataset/tts/texts/hindi_sentences.txt"
output_dir = "./dataset/tts/generated_audio/"
os.makedirs(output_dir, exist_ok=True)

with open(text_file, "r", encoding="utf-8") as f:
    lines = [l.strip() for l in f if l.strip()]

for i, line in enumerate(lines, start=1):
    tts = gTTS(text=line, lang="hi")
    filename = f"{output_dir}{i:03d}.mp3"
    tts.save(filename)
    print("Generated:", filename)

print("All TTS audio generated")
