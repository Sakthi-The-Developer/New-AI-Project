import streamlit as st
import anthropic
import os
from dotenv import load_dotenv
from prompts import INTERVIEW_PROMPT
from database import save_chat
from database import save_chat, load_chat_history


# Load environment variables
load_dotenv()

# Claude Client
client = anthropic.Anthropic(
    api_key=os.getenv("CLAUDE_API_KEY")
)

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖"
)

st.title("🤖 AI Interview Assistant")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

    history = load_chat_history()

    for role, message in history:
        st.session_state.messages.append({
            "role": role,
            "content": message
        })

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    save_chat("user", prompt)

    with st.chat_message("user"):
        st.write(prompt)

    # Build full conversation
    conversation = [
        {
            "role": "user",
            "content": INTERVIEW_PROMPT
        }
    ]

    # Add previous chat history
    for msg in st.session_state.messages:
        conversation.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    # Claude Response
    response = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=700,
        messages=conversation
    )

    reply = response.content[0].text

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    save_chat("assistant", reply)

    with st.chat_message("assistant"):
        st.write(reply)