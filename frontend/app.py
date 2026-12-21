import requests
import streamlit as st

API = "http://127.0.0.1:8000/api"

st.title("Qever AI")

with st.form("new_event", clear_on_submit=True):
    name = st.text_input("Etkinlik adı")
    guests = st.number_input("Misafir sayısı", min_value=0, step=1)
    submitted = st.form_submit_button("Oluştur")

if submitted and name:
    data = {"name": name, "guest_count": guests}
    requests.post(f"{API}/events", json=data, timeout=10)
    st.success("Etkinlik oluşturuldu")

events = requests.get(f"{API}/events", timeout=10).json()
names = [event["name"] for event in events]

choice = st.selectbox("Etkinlik", names)
st.write("Seçilen etkinlik:", choice)
