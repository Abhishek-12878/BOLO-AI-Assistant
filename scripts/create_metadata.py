import os
import csv
import librosa

audio_dir = "./dataset/stt/audio/speaker_01/"
text_file = "./dataset/tts/texts/hindi_sentences.txt"
metadata_file = "./dataset/metadata.csv"

with open(text_file, "r", encoding="utf-8") as f:
    sentences = [l.strip() for l in f if l.strip()]

with open(metadata_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["speaker_id", "filename", "duration_sec", "transcript"])

    for i, sentence in enumerate(sentences, start=1):
        filename = f"{i:03d}.wav"
        path = os.path.join(audio_dir, filename)

        if os.path.exists(path):
            duration = librosa.get_duration(path=path)
            writer.writerow(["speaker_01", filename, duration, sentence])

print("metadata.csv created successfully")
