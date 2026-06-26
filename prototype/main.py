from stt_module import speech_to_text
from llm_module import get_ai_response
from tts_module import text_to_speech

print(" Groq AI Voice Assistant Ready")
print(" Say 'exit' to stop")

while True:
    print("\n Listening...")

    user_text = speech_to_text()
    print(" You:", user_text)

    if not user_text:
        continue

    if "exit" in user_text.lower():
        text_to_speech("Goodbye!")
        break

    ai_reply = get_ai_response(user_text)

    print("/ AI:", ai_reply)

    # Speak ONLY latest reply
    text_to_speech(ai_reply)


