import base64
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/text-to-speech"
headers = {
    "api-subscription-key": API_KEY,
    "Content-Type": "application/json",
}
payload = {
    "text": "டீக்கு இருபது ரூபாய், பஸ்க்கு முப்பது ரூபாய்",
    "language_code": "ta-IN",
    "model": "bulbul:v4-flash",
    "speaker": "simran_en_customer",  # Voices page-la irundhu Tamil voice ID mathikonga
}

response = requests.post(URL, headers=headers, json=payload, timeout=30)
print(response.status_code, response.text)  # Error vandhaa exact kaaranam kaattum
response.raise_for_status()

audio_base64 = response.json()["audios"][0]
with open("sample.wav", "wb") as f:
    f.write(base64.b64decode(audio_base64))

print("sample.wav ready!")