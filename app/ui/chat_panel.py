import streamlit as st
from app.ui.state import init_state

def render_chat(chat_engine):
    init_state()
    st.header("💬 Chat")

    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    prompt = st.chat_input("Ask something...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        answer = chat_engine.chat(prompt)
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()