import streamlit as st
from bot_logic import ChatbotManager
import os

st.set_page_config(page_title="Welfare Scheme Chatbot", page_icon="🏛️")

st.title("Welfare Scheme Chatbot Simulator")
st.markdown("This UI simulates the WhatsApp chat interface for the Welfare Scheme Bot.")

if "bot_manager" not in st.session_state:
    st.session_state.bot_manager = ChatbotManager()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "session_id" not in st.session_state:
    st.session_state.session_id = "streamlit_user_123"

# Initialize conversation
if len(st.session_state.messages) == 0:
    initial_bot_msg = st.session_state.bot_manager.get_response(st.session_state.session_id, "")
    st.session_state.messages.append({"role": "assistant", "content": initial_bot_msg})

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Check if API key is set when they are likely to trigger the RAG query
    if not os.environ.get("GEMINI_API_KEY"):
        st.warning("Please set the GEMINI_API_KEY environment variable to get recommendations.")
        
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Thinking..."):
        bot_response = st.session_state.bot_manager.get_response(st.session_state.session_id, prompt)
        
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)
