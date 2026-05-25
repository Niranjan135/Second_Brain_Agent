import streamlit as st
import sys
import os

# Allow Streamlit to access project modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Agents.agent_controller import handle_user_query


st.set_page_config(page_title="Second Brain Agent", page_icon="🧠")

st.title("🧠 Second Brain AI Agent")
st.write("Your personal AI memory assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask something or store a memory...")

if user_input:

    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get agent response
    response = handle_user_query(user_input)

    # Show agent message
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)