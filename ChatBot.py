import streamlit as st
import nltk
import speech_recognition as sr
import random

# Download NLTK punkt tokenizer
nltk.download("punkt")

# -------------------------------
# Load chatbot dataset
# -------------------------------
def load_data(file_path):
    pairs = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if "\t" in line:
                user, bot = line.strip().split("\t")
                pairs.append((user.lower(), bot))
    return pairs

chat_pairs = load_data("chatbot.txt")

# -------------------------------
# Chatbot response function (keyword match)
# -------------------------------
def chatbot_response(user_input):
    user_input = user_input.lower()
    
    for question, answer in chat_pairs:
        # check if any word in the question is in user input
        if any(word in user_input for word in question.split()):
            return answer
    
    # fallback if no match found
    return random.choice([
        "Sorry, I don't understand.",
        "Can you explain better?",
        "I didn't get that. Please try again."
    ])

# -------------------------------
# Speech Recognition Function
# -------------------------------
def speech_to_text():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        st.info("🎤 Listening... Please speak now")
        audio = recognizer.listen(source)
    
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, I couldn't understand the audio."
    except sr.RequestError:
        return "Error: Speech Recognition service unavailable."

# -------------------------------
# Streamlit App UI
# -------------------------------
st.title("🗣️ Speech Enabled Chatbot")
st.write("You can either type your message OR use your voice.")

# Text input
user_text = st.text_input("Type your message:")

# Buttons for text and voice input
col1, col2 = st.columns(2)

with col1:
    if st.button("💬 Send Text"):
        if user_text:
            bot_reply = chatbot_response(user_text)
            st.success("🤖 Chatbot Response:")
            st.write(bot_reply)
        else:
            st.warning("Please type something first.")

with col2:
    if st.button("🎙️ Speak"):
        user_text = speech_to_text()
        st.write("✅ You said:", user_text)
        bot_reply = chatbot_response(user_text)
        st.success("🤖 Chatbot Response:")
        st.write(bot_reply)


