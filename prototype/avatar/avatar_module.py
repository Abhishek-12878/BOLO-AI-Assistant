import os
import time
from PIL import Image, ImageTk

SIGN_MAP = {
    "नमस्ते": "hello.png",
    "मदद": "help.png",
    "हाँ": "yes.png",
    "नहीं": "no.png"
}

SIGN_DIR = os.path.join("prototype", "avatar", "signs")

def play_sign_avatar(text, label, root):
    """
    Shows sign images one-by-one for matched words
    """
    words = text.split()

    for word in words:
        if word in SIGN_MAP:
            img_path = os.path.join(SIGN_DIR, SIGN_MAP[word])
            if os.path.exists(img_path):
                img = Image.open(img_path).resize((220, 220))
                photo = ImageTk.PhotoImage(img)

                label.config(image=photo)
                label.image = photo
                root.update()

                time.sleep(1)  # pause between signs
