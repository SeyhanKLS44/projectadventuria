import streamlit as st
from ProjectAdventuria import main  # importiert deine main-Funktion

st.set_page_config(page_title="Adventuria", page_icon="🎮")

st.title("🎮 Project Adventuria")

st.write("Willkommen! Klicke auf START, um dein Programm auszuführen.")

if st.button("START"):
    try:
        ergebnis = main()   # startet dein Programm
        st.success(ergebnis)
    except Exception as e:
        st.error(f"Es ist ein Fehler passiert: {e}")
