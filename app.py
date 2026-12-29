import sys
from pathlib import Path

import streamlit as st

# Locate the src folder
PROJECT_DIR = Path(__file__).resolve().parent

sys.path.insert(0, str(PROJECT_DIR / "src"))

from agent import run_agent
from conversation_memory import ConversationMemory


# Configure webpage
st.set_page_config(
    page_title="TechStore AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# Initialize session memory
if "memory" not in st.session_state:

    st.session_state.memory = ConversationMemory(
        max_turns=5
    )


# Initialize chat messages
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I'm your TechStore AI assistant. "
                "How can I help you today?"
            )
        }
    ]


# Sidebar
with st.sidebar:

    st.title("🤖 TechStore AI")

    st.write("Intelligent Customer Support")

    st.divider()

    st.subheader("Available Features")

    st.write("📦 Order Tracking")
    st.write("💳 Refund Status")
    st.write("🔍 Company Policy Search")
    st.write("🎫 Support Tickets")
    st.write("🧠 Conversational Memory")

    st.divider()

    st.subheader("Sample Order IDs")

    st.code("ORD1001\nORD1002\nORD1003")

    st.caption(
        "Demo application using simulated order data."
    )

    if st.button("Clear Conversation"):

        st.session_state.memory.clear_history()

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! How can I help you?"
            }
        ]

        st.rerun()

    st.divider()

    st.caption("Powered by Gemini, LangChain and FAISS")


# Main interface
st.title("TechStore AI Assistant")

st.caption(
    "Intelligent customer support powered by Agentic AI"
)

st.divider()


# Display previous chat messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# Customer input
question = st.chat_input(
    "Ask me anything about your order..."
)


if question:

    # Store customer message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)


    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                answer = run_agent(
                    question,
                    st.session_state.memory
                )

            except Exception:

                answer = (
                    "I'm experiencing a temporary "
                    "technical issue. Please try again."
                )

        st.markdown(answer)


    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })