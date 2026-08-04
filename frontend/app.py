import streamlit as st
import requests
from config import API_BASE_URL

st.title("Hello AI")
if st.button("Get message from backend"):
    try:
        response = requests.get(API_BASE_URL)
        response.raise_for_status()
        data = response.json()
        st.success(data["message"])
    except requests.exceptions.ConnectionError:
        st.error("Can't reach the backend. Is it running on port 8000?")

with st.form(key="new_post"):
    post_title = st.text_input("Enter the title for your Post")
    post_content = st.text_input("Enter the content for your Post")
    post_button = st.form_submit_button(label="Post")

if post_button:
    if post_title and post_content:
        try:
            form_data = {'title': post_title, 'content':post_content}
            response = requests.post(f'{API_BASE_URL}echo',json=form_data)
            st.success(f"Post title: {post_title} and Post content: {post_content}")
        except requests.exceptions.HTTPError as http_err:
            status_code = response.status_code
            st.error(f"HTTP Error occurred: Status Code {status_code}")
            if status_code == 404:
                st.warning("The requested resource was not found.")
            elif status_code == 500:
                st.warning("Server error. Please try again later.")
    else:
        st.error(f"Please enter the title and content before clicking Post button.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.form(key="chat"):
    chat_message = st.text_input("Type to chat")
    send_button = st.form_submit_button(label="Send")

if send_button:
    if chat_message:
        st.session_state.chat_history.append({"role": "user", "text": chat_message})
        with st.spinner("Thinking"):
            try:
                response = requests.post(f'{API_BASE_URL}chat',json={"messages": st.session_state.chat_history})
                response.raise_for_status()
                data = response.json()
                st.session_state.chat_history.append({"role": "assistant", "text": data["reply"]})
            except requests.exceptions.ConnectionError:
                st.error("Can't reach the backend. Is it running on port 8000?")
            except requests.exceptions.HTTPError as http_err:
                st.error(f"Backend returned {response.status_code}: {response.text}")

    else:
        st.error("Please type first before sending.")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])
