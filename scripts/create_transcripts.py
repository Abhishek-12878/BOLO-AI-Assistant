import json

text_file = "./dataset/tts/texts/hindi_sentences.txt"

with open(text_file, "r", encoding="utf-8") as f:
    sentences = [l.strip() for l in f if l.strip()]

transcripts = {f"{i:03d}.wav": s for i, s in enumerate(sentences, start=1)}

with open("./dataset/stt/transcripts/speaker_01.json", "w", encoding="utf-8") as f:
    json.dump(transcripts, f, ensure_ascii=False, indent=4)

print("Transcripts JSON created")
