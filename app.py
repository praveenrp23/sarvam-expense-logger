import os
import pandas as pd
import streamlit as st
from sarvam_client import parse_expenses, save_to_csv, transcribe_audio

CSV_FILE = "expenses.csv"

st.set_page_config(page_title="Sarvam Expense Logger", page_icon="💸", layout="centered")
st.title("💸 Sarvam Expense Logger")
st.caption("Log daily expenses in Tamil, Tanglish, or English using Voice or Text.")

# Input tabs
tab_text, tab_voice = st.tabs(["✍️ Type Expense", "🎙️ Upload Voice Note"])

with tab_text:
    user_text = st.text_area(
        "Selavu sollunga",
        placeholder="e.g., Tea ku 20 ruba, bus ku 30 ruba, notebook ku 60 ruba",
        height=100,
    )
    if st.button("Log Text Expense", type="primary"):
        if not user_text.strip():
            st.warning("First edhavathu expense type pannunga!")
        else:
            with st.spinner("Sarvam 105B parse pannudhu..."):
                try:
                    parsed = parse_expenses(user_text.strip())
                    save_to_csv(parsed, CSV_FILE)
                    st.success(f"{len(parsed)} expense(s) save aagiduchu!")
                    st.dataframe(pd.DataFrame(parsed), use_container_width=True)
                except Exception as e:
                    st.error(f"Error: {e}")

with tab_voice:
    audio_file = st.file_uploader("Upload audio (.wav / .mp3)", type=["wav", "mp3"])
    if audio_file and st.button("Transcribe & Log", type="primary"):
        temp_path = f"temp_{audio_file.name}"
        with open(temp_path, "wb") as f:
            f.write(audio_file.getbuffer())

        try:
            with st.spinner("Saaras v4 audio transcribe pannudhu..."):
                transcript = transcribe_audio(temp_path)
            st.info(f"**Transcript:** {transcript}")

            with st.spinner("Sarvam 105B expense pirikkudhu..."):
                parsed = parse_expenses(transcript)
                save_to_csv(parsed, CSV_FILE)

            st.success(f"{len(parsed)} expense(s) save aagiduchu!")
            st.dataframe(pd.DataFrame(parsed), use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

st.divider()
st.subheader("📊 Logged Expenses")

if os.path.isfile(CSV_FILE):
    df = pd.read_csv(CSV_FILE)
    if not df.empty:
        total_spent = pd.to_numeric(df["amount"], errors="coerce").sum()
        st.metric("Total Spent (₹)", f"₹{total_spent:,.2f}")
        st.dataframe(df.iloc[::-1], use_container_width=True)

        st.subheader("📈 Category-wise Breakdown")
        category_totals = df.groupby("category")["amount"].sum()
        st.bar_chart(category_totals)
    else:
        st.info("Innum expenses log pannala.")
else:
    st.info("First expense log pannadhum `expenses.csv` inga kaattum.")
