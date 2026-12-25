import csv
import json
import os
import re
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")
URL = "https://api.sarvam.ai/v1/chat/completions"


def parse_expenses(text: str) -> list[dict]:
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

    response = requests.post(URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]

    # JSON array [...] mattum extract panrom
    match = re.search(r"\[.*\]", content, re.DOTALL)
    if not match:
        raise ValueError(f"Valid JSON kidaikala: {content}")

    return json.loads(match.group(0))


def save_to_csv(expenses: list[dict], filename: str = "expenses.csv") -> None:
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


if __name__ == "__main__":
    sample_text = input("Selavu sollu (e.g. Tea ku 20 ruba, bus ku 30 ruba): ")
    parsed = parse_expenses(sample_text)
    print("\nParsed expenses:", parsed)
    save_to_csv(parsed)
    print("expenses.csv file-la save aagiduchu!")
