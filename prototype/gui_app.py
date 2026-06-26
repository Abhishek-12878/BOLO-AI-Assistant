import customtkinter as ctk
from llm_module import get_ai_response
from tts_module import text_to_speech
from logger import save_log
from datetime import datetime

# ---------------- APP CONFIG ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Hindi AI Assistant (Domain-Aware)")
app.geometry("1000x650")

# ---------------- HEADER ----------------
title = ctk.CTkLabel(
    app,
    text="Hindi AI Assistant (Domain-Aware)",
    font=("Segoe UI", 22, "bold")
)
title.pack(pady=10)

domain_label = ctk.CTkLabel(
    app,
    text="Domain: --",
    font=("Segoe UI", 14, "bold"),
    text_color="#00ffcc"
)
domain_label.pack()

# ---------------- CHAT BOX ----------------
chat_box = ctk.CTkTextbox(
    app,
    width=900,
    height=420,
    font=("Segoe UI", 15),
    wrap="word"
)
chat_box.pack(pady=10)
chat_box.configure(state="normal")

# ---------------- MESSAGE HELPERS ----------------
def insert_user_message(text):
    chat_box.insert("end", f"\n🧑 {text}\n", "user")
    chat_box.tag_config(
        "user",
        foreground="#4aa3ff",
        justify="right",
        spacing1=5,
        spacing3=5
    )

def insert_ai_message(text):
    chat_box.insert("end", f"\n🤖 {text}\n", "ai")
    chat_box.tag_config(
        "ai",
        foreground="#e0e0e0",
        justify="left",
        spacing1=5,
        spacing3=5
    )

def show_typing():
    chat_box.insert("end", "\n🤖 AI is typing...\n", "typing")
    chat_box.tag_config("typing", foreground="#aaaaaa")
    chat_box.see("end")
    app.update()

def remove_typing():
    try:
        chat_box.delete("end-2l", "end")
    except:
        pass

# ---------------- CONTROLS ----------------
control_frame = ctk.CTkFrame(app)
control_frame.pack(pady=10)

text_entry = ctk.CTkEntry(
    control_frame,
    width=600,
    font=("Segoe UI", 14),
    placeholder_text="यहाँ अपना प्रश्न लिखें..."
)
text_entry.grid(row=0, column=0, padx=10)

speak_enabled = ctk.BooleanVar(value=True)

speak_toggle = ctk.CTkCheckBox(
    control_frame,
    text="🔊 Speak AI Response",
    variable=speak_enabled
)
speak_toggle.grid(row=0, column=1, padx=10)

# ---------------- DOMAIN DETECTION ----------------
def detect_domain(text):
    text = text.lower()
    if any(k in text for k in ["दर्द", "बीमारी", "स्वास्थ्य", "दवा", "इलाज"]):
        return "health"
    if any(k in text for k in ["मौसम", "बारिश", "तापमान"]):
        return "weather"
    if any(k in text for k in ["परीक्षा", "पढ़ाई", "कोर्स"]):
        return "education"
    if any(k in text for k in ["यात्रा", "ट्रेन", "बस"]):
        return "travel"
    return "general"

# ---------------- SEND FUNCTION ----------------
def send_text():
    user_text = text_entry.get().strip()
    if not user_text:
        return

    text_entry.delete(0, "end")

    domain = detect_domain(user_text)
    domain_label.configure(text=f"Domain: {domain.upper()}")

    insert_user_message(user_text)
    show_typing()

    ai_response = get_ai_response(user_text, domain)

    remove_typing()
    insert_ai_message(ai_response)
    chat_box.see("end")

    save_log(domain, user_text, ai_response)

    if speak_enabled.get():
        text_to_speech(ai_response)

# ---------------- BUTTONS ----------------
send_btn = ctk.CTkButton(
    control_frame,
    text="Send",
    command=send_text,
    width=120
)
send_btn.grid(row=0, column=2, padx=10)

def clear_chat():
    chat_box.delete("1.0", "end")

clear_btn = ctk.CTkButton(
    app,
    text="Clear Chat",
    command=clear_chat,
    width=150
)
clear_btn.pack(pady=5)

# ---------------- FOOTER ----------------
footer = ctk.CTkLabel(
    app,
    text="Assistive Hindi AI System | Text + Voice | Domain-Aware | CSV Dataset Logging",
    font=("Segoe UI", 12),
    text_color="#888888"
)
footer.pack(pady=5)

# ---------------- RUN ----------------
app.mainloop()
