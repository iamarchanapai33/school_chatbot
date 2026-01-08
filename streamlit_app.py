import streamlit as st
import sys
import os

# Add app folder to Python path
current_dir = os.path.dirname(__file__)
sys.path.append(os.path.join(current_dir, "..", "app"))

from chatbot import chat

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AECS Chatbot", page_icon="🤖", layout="wide")

# ------------------ LOGO AND HEADER ------------------
st.image(r"C:\Users\Admin\Documents\AI_Chatbot\ui\assets\logo.png", width=150)  # Add your school logo here
st.title("🤖 AECS Magnolia Maaruti School Chatbot")
st.markdown("Ask any question about the school! 🎓")  # Optional description
st.markdown("---")  # Separator line

# ------------------ CHAT HISTORY ------------------
if 'history' not in st.session_state:
    st.session_state.history = []

# ------------------ USER INPUT ------------------
user_input = st.text_input("Type your question here:")

if user_input:
    response = chat(user_input)
    st.session_state.history.append((user_input, response))

# ------------------ DISPLAY CHAT HISTORY ------------------
for user_q, bot_a in st.session_state.history:
    st.markdown(f"<p style='color:blue'><b>You:</b> {user_q}</p>", unsafe_allow_html=True)
    st.markdown(f"<p style='color:green'><b>Bot:</b> {bot_a}</p>", unsafe_allow_html=True)
