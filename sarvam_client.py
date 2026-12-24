import os
import requests
from dotenv import load_dotenv

# .env file-la irundhu secret API key-a load panrom
load_dotenv()
API_KEY = os.getenv("SARVAM_API_KEY")

if not API_KEY:
    print("Error: SARVAM_API_KEY kidaikala! .env file check pannunga.")
else:
    print("API Key loaded successfully!")
