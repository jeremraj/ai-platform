import streamlit as st
import requests

st.title("Hello AI")
if st.button("Get message from backend"):
    try:
        response = requests.get("http://localhost:8000/")
        response.raise_for_status()
        data = response.json()
        st.success(data["message"])
    except requests.exceptions.ConnectionError:
        st.error("Can't reach the backend. Is it running on port 8000?")
