import requests
import streamlit as st

API = "http://127.0.0.1:8000/api"

st.title("Qever AI")

events = requests.get(f"{API}/events", timeout=10).json()
names = [event["name"] for event in events]

choice = st.selectbox("Etkinlik", names)
st.write("Seçilen etkinlik:", choice)
