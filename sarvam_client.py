import base64
import csv
import json
import os
import re
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")

CHAT_URL = "https://api.sarvam.ai/v1/chat/completions"
STT_URL = "https://api.sarvam.ai/speech-to-text"
TTS_URL = "https://api.sarvam.ai/text-to-speech"


def transcribe_audio(audio_path: str) -> str:
    """Saaras v4 API use panni audio file-a text-ah maathum."""
    if not API_KEY:
        raise ValueError("SARVAM_API_KEY missing! .env file check pannunga.")
    if not os.path.isfile(audio_path):
        raise FileNotFoundError(f"Audio file kidaikala: {audio_path}")

    headers = {"api-subscription-key": API_KEY}
    content_type = "audio/mpeg" if audio_path.lower().endswith(".mp3") else "audio/wav"

    with open(audio_path, "rb") as f:
        files = {"file": (os.path.basename(audio_path), f, content_type)}
        data = {
            "model": "saaras:v4",
            "mode": "transcribe",
            "language_code": "ta-IN",
        }
        response = requests.post(
            STT_URL, headers=headers, files=files, data=data, timeout=60
        )

    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
    response.raise_for_status()
    return response.json().get("transcript", "").strip()


def parse_expenses(text: str) -> list[dict]:
    """Sarvam 105B use panni text-la irundhu item, amount, category pirikkum."""
    if not API_KEY:
        raise ValueError("SARVAM_API_KEY missing! .env file check pannunga.")

    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "model": "sarvam-105b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an expense parser. Extract item, amount (in INR as a number), "
                    "and category (Food, Transport, Stationery, Study, Bills, Entertainment, Other) "
                    "from Tamil/Tanglish/English text. Return ONLY a valid JSON array."
                ),
            },
            {"role": "user", "content": text},
        ],
    }

    response = requests.post(CHAT_URL, headers=headers, json=payload, timeout=30)
    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]

    match = re.search(r"\[.*\]", content, re.DOTALL)
    if not match:
        raise ValueError(f"Valid JSON kidaikala: {content}")

    return json.loads(match.group(0))


def save_to_csv(expenses: list[dict], filename: str = "expenses.csv") -> None:
    """Extracted expenses-a expenses.csv file-la append pannum."""
    file_exists = os.path.isfile(filename)
    today = datetime.now().strftime("%Y-%m-%d")

    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "item", "amount", "category"])
        for exp in expenses:
            writer.writerow([
                today,
                exp.get("item", "Unknown"),
                exp.get("amount", 0),
                exp.get("category", "Other"),
            ])


def generate_saving_tips(expenses_summary: str) -> str:
    """Sarvam 105B use panni expenses summary-ku practical saving tips kudukkum."""
    if not API_KEY:
        raise ValueError("SARVAM_API_KEY missing! .env file check pannunga.")

    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "model": "sarvam-105b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a friendly personal finance advisor for Indian students. "
                    "Based on the user's expense summary, give 2-3 short, practical money-saving tips "
                    "in simple Tanglish or Tamil. Keep it concise (under 80 words)."
                ),
            },
            {"role": "user", "content": expenses_summary},
        ],
    }

    response = requests.post(CHAT_URL, headers=headers, json=payload, timeout=30)
    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


def text_to_speech(text: str, speaker: str = "simran_en_customer") -> bytes:
    """Bulbul TTS use panni text-a WAV audio bytes-ah maathum."""
    if not API_KEY:
        raise ValueError("SARVAM_API_KEY missing! .env file check pannunga.")

    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "text": text[:500],
        "language_code": "ta-IN",
        "model": "bulbul:v4-flash",
        "speaker": speaker,
    }

    response = requests.post(TTS_URL, headers=headers, json=payload, timeout=30)
    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
    response.raise_for_status()
    audio_base64 = response.json()["audios"][0]
    return base64.b64decode(audio_base64)


if __name__ == "__main__":
    print("=== Sarvam Expense Logger ===")
    print("1. Type expense (Text)")
    print("2. Upload audio file (Voice - .wav / .mp3)")
    choice = input("Choose (1 or 2): ").strip()

    try:
        if choice == "1":
            user_text = input("Selavu sollu (e.g. Tea ku 20 ruba, bus ku 30 ruba): ").strip()
        elif choice == "2":
            audio_file = input("Audio file path kudu (e.g. sample.wav): ").strip().strip('"')
            print("Audio transcribe aagudhu (Saaras v4)...")
            user_text = transcribe_audio(audio_file)
            print(f"Transcript: {user_text}")
        else:
            print("Invalid choice! 1 illa 2 select pannunga.")
            raise SystemExit(1)

        if not user_text:
            print("Input empty-ah irukku!")
            raise SystemExit(1)

        parsed = parse_expenses(user_text)
        print("\nParsed expenses:", parsed)
        save_to_csv(parsed)
        print("expenses.csv file-la save aagiduchu!")

    except Exception as e:
        print(f"Error: {e}")
