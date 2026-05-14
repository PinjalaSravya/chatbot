
import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
API_KEY = "AIzaSyB2eiBGLP9wX51pZaPN_hl5Ys_AfriiZac"
st.title("Gemini Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type a message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Build history for the API
    history = [
        types.Content(
            role=m["role"],
            parts=[types.Part(text=m["content"])]
        )
        for m in st.session_state.messages
    ]

    # Create a fresh client every time
    client = genai.Client(api_key=API_KEY)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history
    )
    bot_reply = response.text

    st.session_state.messages.append({"role": "model", "content": bot_reply})
    with st.chat_message("assistant"):
        st.write(bot_reply)