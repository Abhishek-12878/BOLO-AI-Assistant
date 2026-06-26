import sounddevice as sd
import wavio
import time
import os

text_file = "./dataset/tts/texts/hindi_sentences.txt"
audio_dir = "./dataset/stt/audio/speaker_01/"
os.makedirs(audio_dir, exist_ok=True)

with open(text_file, "r", encoding="utf-8") as f:
    sentences = [l.strip() for l in f if l.strip()]

fs = 44100

for i, sentence in enumerate(sentences, start=1):
    print(f"\n[{i}/{len(sentences)}] बोलिए: {sentence}")
    time.sleep(2)

    audio = sd.rec(int(4 * fs), samplerate=fs, channels=1)
    sd.wait()

    filename = f"{audio_dir}{i:03d}.wav"
    wavio.write(filename, audio, fs, sampwidth=2)

    print("Saved:", filename)

print(" All unique audio recorded")
