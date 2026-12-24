import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/v1/chat/completions"

headers = {
    "api-subscription-key": API_KEY,
    "Content-Type": "application/json",
}

payload = {
    "model": "sarvam-105b",
    "messages": [
        {
            "role": "system",
            "content": "You are an expense parser. Extract item, amount (in INR), and category from Tamil/Tanglish text. Return ONLY a clean JSON list.",
        },
        {
            "role": "user",
            "content": "Tea ku 20 ruba, bus ku 30 ruba, notebook ku 60 ruba",
        },
    ],
}

response = requests.post(URL, headers=headers, json=payload)
print("Status code:", response.status_code)
print(response.json())
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")

URL = "https://api.sarvam.ai/v1/chat/completions"

headers = {
    "api-subscription-key": API_KEY,
    "Content-Type": "application/json",
}

payload = {
    "model": "sarvam-105b",
    "messages": [
        {
            "role": "system",
            "content": "You are an expense parser. Extract item, amount (in INR), and category from Tamil/Tanglish text. Return ONLY a clean JSON list.",
        },
        {
            "role": "user",
            "content": "Tea ku 20 ruba, bus ku 30 ruba, notebook ku 60 ruba",
        },
    ],
}

response = requests.post(URL, headers=headers, json=payload)
print("Status code:", response.status_code)
print(response.json())
