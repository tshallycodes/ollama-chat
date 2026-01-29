# app.py
import streamlit as st
from ollama import chat  # pip install ollama

st.set_page_config(page_title="Local Gen AI with Ollama")

st.title("Local Generative AI (Ollama)")

# Sidebar: choose a model you pulled with Ollama
model_name = st.sidebar.selectbox(
    "Choose a model",
    ["llama3.2:latest", "phi-2:latest", "gemma:latest"]
)

# Chat history (stored in session)
if "messages" not in st.session_state:
    st.session_state.messages = []

# User input
user_input = st.text_input("You:", key="input_text")

if st.button("Send") and user_input:
    # Append user message to session
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Call Ollama locally
    try:
        response = chat(
            model=model_name,
            messages=st.session_state.messages
        )
        ai_message = response["message"]["content"]
        st.session_state.messages.append({"role": "assistant", "content": ai_message})
    except Exception as e:
        st.error(f"Error: {e}")
        ai_message = "No response"

# Display chat
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**AI:** {msg['content']}")