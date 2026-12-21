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

if not events:
    st.info("Önce bir etkinlik oluştur.")
    st.stop()

event = st.selectbox("Etkinlik", events, format_func=lambda e: e["name"])
photos_url = f"{API}/events/{event['id']}/photos"

files = st.file_uploader("Fotoğraf seç", type=["jpg", "png"], accept_multiple_files=True)

if st.button("Yükle") and files:
    for file in files:
        photo = (file.name, file.getvalue(), file.type)
        requests.post(photos_url, files={"files": photo}, timeout=30)
    st.success(f"{len(files)} fotoğraf yüklendi")

