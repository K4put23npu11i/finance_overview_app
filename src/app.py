# app.py
import streamlit as st
import os

st.set_page_config(page_title="Simple Tool", page_icon="🚀")

st.title("🚀 Simple Tool")
st.write("Willkommen! Das ist eine einfache Demo-App.")

# --- Eingabe ---
name = st.text_input("Wie heißt du?", placeholder="Dein Name...")

if name:
    st.success(f"Hallo, {name}! 👋 Schön, dass du hier bist.")

# --- Schieberegler ---
zahl = st.slider("Wähle eine Zahl", min_value=1, max_value=100, value=42)
st.write(f"Du hast **{zahl}** gewählt. Das Doppelte ist **{zahl * 2}**.")

# --- Button ---
if st.button("Klick mich!"):
    st.balloons()
    st.info("🎉 Super! Du hast den Button geklickt.")
    
APP_ENV = os.getenv("APP_ENV", "dev")
st.write(f"Umgebung: {APP_ENV}")
