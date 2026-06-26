import whisper
import sounddevice as sd
import numpy as np
import noisereduce as nr
from scipy.io.wavfile import write

model = whisper.load_model("base")

def speech_to_text(duration=4, fs=16000):
    print("Speak...")

    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.float32)
    sd.wait()

    reduced = nr.reduce_noise(y=audio.flatten(), sr=fs)

    write("input.wav", fs, reduced)

    result = model.transcribe("input.wav", language="hi", fp16=False)
    return result["text"].strip()
