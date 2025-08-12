from huggingface_hub import InferenceClient
import os
import streamlit as st
import time
import numpy
import PyPDF2
import speech_recognition as sr
import googletrans as Translator

#HF_TOKEN
HF_TOKEN = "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" #Your token here 
Client = InferenceClient(model="mistralai/Mistral-7B-Instruct-v0.3", token = HF_TOKEN)

#CONFIG
st.set_page_config(
    page_title="Chatbot for Dumbshit Science",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("<h2 style='text-align: center;'>💬 Mistral 7B GenAI Chatbot</h2>", unsafe_allow_html=True)

# Sidebar settings
st.sidebar.title("⚙️ Settings")
voice_input = st.sidebar.checkbox("🎤 Enable Voice Input")
lang = st.sidebar.selectbox("🌐 Language", ["English", "Urdu", "French", "Arabic", "Spanish", "German"])
tone = st.sidebar.radio("🗣️ Tone of Response", ["Neutral", "Casual", "Angry", "Sarcastic", "Charming"])
pdfs = st.sidebar.file_uploader("📚 Upload PDFs", type=["pdf"], accept_multiple_files=True)

# Session State for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Export Chat
if st.sidebar.button("📥 Export Chat"):
    chat_text = "\n\n".join([f"{role}: {msg}" for role, msg in st.session_state.chat_history])
    st.download_button("Download Chat as Text", chat_text, file_name="chat_history.txt")

# Chat Input
user_input = st.text_input(
    label="Your Question",
    placeholder="💬 Ask me anything about Dumbshit Science",
    label_visibility="collapsed"
)

# Handle Response
if user_input:
    with st.spinner("🤖 Mistral is doing Dumbshit..."):
        try:
            response = Client.chat_completion(
                model="mistralai/Mistral-7B-Instruct-v0.3",
                messages=[
                    {"role": "system", "content": f"Respond with a {lang} with a {tone.lower()} tone."},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=300,
                temperature=1.0
            )

            bot_reply = response.choices[0].message["content"]

            # Save to chat history
            st.session_state.chat_history.append(("You", user_input))
            st.session_state.chat_history.append(("Mistral", bot_reply))

        except Exception as e:
            st.error(f"Error: {e}")

# Display Chat History
for speaker, message in st.session_state.chat_history:
    align = "left" if speaker == "Mistral" else "right"
    st.markdown(f"<div style='text-align: {align};'><b>{speaker}:</b> {message}</div>", unsafe_allow_html=True)