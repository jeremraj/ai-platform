import streamlit as st
import requests
from config import BACKEND_URL

st.title("Hello AI")
if st.button("Get message from backend"):
    try:
        response = requests.get(f"{BACKEND_URL}/api/v1/")
        response.raise_for_status()
        data = response.json()
        st.success(data["message"])
    except requests.exceptions.ConnectionError:
        st.error("Can't reach the backend. Is it running on port 8000?")
