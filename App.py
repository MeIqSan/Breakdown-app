import streamlit as st
import pandas as pd
import google.generativeai as genai

st.set_page_config(page_title="Breakdown Log", layout="wide")
st.title("🔧 Breakdown Log - Maintenance")

GEMINI_KEY = "AQ.Ab8RN6K0kBqN2vE4eB7vR3l8dWn0fJ1f6xD2dV5v9oG9hY6rP4lM2nB8vC1xZ9"
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

SHEET_URL = "https://docs.google.com/spreadsheets/d/1YfU7NcVUMR0xZYI9q3LkcPNqyS8WNd7CNwKJ3V4kdH8/export?format=csv"

try:
    df = pd.read_csv(SHEET_URL, skiprows=2)
    df.columns = [c.strip() for c in df.columns]
    df = df.dropna(how="all")
    st.success(f"Jumpa {len(df)} rekod breakdown")

    mesin = st.selectbox("Filter Mesin", ["Semua"] + sorted(df['MachineName'].dropna().astype(str).unique().tolist()))
    if mesin != "Semua":
        df_show = df[df['MachineName'].astype(str) == mesin]
    else:
        df_show = df
    st.dataframe(df_show, use_container_width=True)

    st.divider()
    st.subheader("🤖 Tanya AI - Diagnose Kerosakan")
    prob = st.text_area("Cerita problem mesin, contoh: ANNEALING 2 TEMP DOWN, breaker trip")
    if st.button("Diagnose dengan AI"):
        if prob:
            with st.spinner("AI tengah fikir..."):
                prompt = "Diagnose breakdown: " + prob
                res = model.generate_content(prompt)
                st.write(res.text)
        else:
            st.warning("Tulis problem dulu")
except Exception as e:
    st.error(f"Sheet belum Publish lagi. Error: {e}")
    st.info("Pergi Sheet > File > Share > Publish to web > Publish")
