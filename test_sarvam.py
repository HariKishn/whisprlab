
import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise RuntimeError("API key not found in .env")

client = SarvamAI(api_subscription_key=api_key)

print("Connecting WhisperLab to Sarvam AI...")

response = client.chat.completions_v2(
    model="sarvam-105b-conversations",
    messages=[
        {
            "role": "system",
            "content": (
                "You are WhisperLab, a friendly voice-first "
                "electronics laboratory tutor. "
                "Guide students one step at a time."
            )
        },
        {
            "role": "user",
            "content": (
                "Introduce yourself and explain how you "
                "can help me debug a full adder circuit."
            )
        }
    ],
    max_tokens=200
)

print("\nWhisperLab:")
print(response.choices[0].message.content)
