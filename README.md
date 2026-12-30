# 💸 Sarvam Expense Logger

A voice- and text-based personal expense tracker built for the **Sarvam Year-End Hackathon (Save More Money track)**. Log daily expenses effortlessly in **Tamil, Tanglish, or English**, view category-wise spending breakdowns, and get personalized **AI saving tips with voice replies** powered by Sarvam AI.

---

## ✨ Features

* **Multi-Modal Input (3 Tabs):**
  * **✍️ Type Expense:** Enter expenses naturally in Tamil, Tanglish, or English (e.g., *"Tea ku 20 ruba, bus ku 30 ruba"*).
  * **🎙️ Record Voice:** Live microphone recording directly in the browser using Streamlit's `st.audio_input()`.
  * **📂 Upload Audio:** Upload `.wav` or `.mp3` voice notes for instant transcription and logging.
* **Smart Expense Parsing:** Extracts structured `item`, `amount` (INR), and `category` (`Food`, `Transport`, `Stationery`, `Study`, `Bills`, `Entertainment`, `Other`) as clean JSON.
* **Persistent Storage & Analytics:** Automatically logs entries to `expenses.csv` (UTF-8) with total spend metrics, transaction history, and a category-wise bar chart.
* **AI Saving Tips & Voice Reply:** Analyzes your spending breakdown to generate concise, practical saving tips in Tanglish/Tamil and reads them aloud using Sarvam TTS.

---

## 🛠️ Tech Stack & Sarvam AI APIs

* **LLM / Expense Parser & Saving Tips:** `sarvam-105b` (Chat Completions API)
* **Speech-to-Text (STT):** `saaras:v4` (`transcribe` mode, `ta-IN`)
* **Text-to-Speech (TTS):** `bulbul:v4-flash`
* **Frontend / UI:** Streamlit
* **Backend & Data:** Python, Requests, Pandas, `python-dotenv`, CSV (UTF-8)

---

## 📁 Project Structure

```text
sarvam-expense-logger/
├── app.py                  # Streamlit web application (3-tab UI + charts + voice reply)
├── sarvam_client.py        # Core Sarvam AI API helpers (STT, LLM parsing, CSV, Tips, TTS)
├── generate_test_audio.py  # Utility script to generate sample Tamil WAV using Bulbul TTS
├── expenses.csv            # Local UTF-8 CSV storage for logged expenses
├── requirements.txt        # Python dependencies
├── .env                    # API key (ignored by Git)
└── .gitignore              # Excludes .env, __pycache__/, etc.
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/praveenrp23/sarvam-expense-logger.git
cd sarvam-expense-logger
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your Sarvam AI API key:
```env
SARVAM_API_KEY=your_sarvam_api_key_here
```

### 4. Run the App
```bash
streamlit run app.py
```
The app will open in your browser at `http://localhost:8501`.

---

### 5. Demo Video Link
* Link : [Demo Video](https://drive.google.com/file/d/1irNarc5Ss93GQsB9-x3lh6VOtspg5WtZ/view?usp=drive_link)

## 🔮 Future Enhancements

* Monthly/weekly date filters and budget threshold alerts.
* Support for additional Indian languages and code-mixed (`codemix`) transcription mode.
* Exportable monthly summary reports (PDF/CSV).

---

## 👨‍💻 Author

**Praveen R**
* GitHub: [@praveenrp23](https://github.com/praveenrp23)
* LinkedIn: [praveenrp23](https://www.linkedin.com/in/praveenrp23)
