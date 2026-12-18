import streamlit as st
import pandas as pd
import google.generativeai as genai
st.set_page_config(page_title="Breakdown AI")
st.title("⚡ Breakdown AI")
GEMINI_KEY = "AQ.Ab8RN6KO5HO60U7IV_HZXjmKIsOt4fS5F1Tn9BNp46PZt9o3xw"
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")
SHEET_URL = "https://docs.google.com/spreadsheets/d/1YfU7NcVUMR0xZYI9q3LkcPNqyS8WNd7CNwKJ3V4kdH8/export?format=csv"
df = pd.read_csv(SHEET_URL)
df.columns = df.columns.str.strip()
machine = st.selectbox("Pilih Machine", sorted(df['MachineName'].dropna().unique()))
symptom_list = df[df['MachineName'] == machine]['OthersProblem'].dropna().unique().tolist()
symptom = st.selectbox("Pilih Simptom", symptom_list)
if st.button("Cari Solution"):
    history = df[df['MachineName'] == machine].to_string()
    prompt = f"Machine: {machine}, Simptom: {symptom}, Data lama: {history}. Bagi dalam Melayu, 3 punca paling mungkin, step check, dan last kali jadi bila."
    res = model.generate_content(prompt)
    st.write(res.text)
    st.dataframe(df[df['MachineName'] == machine])
