from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_ai_response(text, domain):
    system_prompt = f"""
You are a helpful Hindi AI assistant.
Domain: {domain}

Rules:
- Give direct, accurate answers.
- Do NOT suggest visiting websites.
- Respond naturally in Hindi.
- If exact real-time data is unavailable, give a reasonable estimate.
- Keep formatting clean (numbers/bullets allowed, no stars).
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        temperature=0.6
    )

    return completion.choices[0].message.content.strip()
