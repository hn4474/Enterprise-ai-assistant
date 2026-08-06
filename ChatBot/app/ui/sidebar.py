import streamlit as st
from app.models.schemas import Message


def render_sidebar(repo, session_id: str):
    with st.sidebar:
        st.markdown("<h3 style='font-weight: 500; letter-spacing: -0.5px;'>Configuration</h3>", unsafe_allow_html=True)
        st.markdown("<p style='font-size: 0.85rem; color: #94A3B8; margin-bottom: 2rem;'>Initialize model parameters.</p>", unsafe_allow_html=True)

        system_message = st.text_input(label="System Prompt", placeholder="Define context parameters...")
        if system_message:
            existing = repo.load_messages(session_id)
            if not any(m.role == "system" for m in existing):
                repo.save_message(session_id, Message(role="system", content=system_message))

        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h3 style='font-weight: 500; letter-spacing: -0.5px;'>Session Data</h3>", unsafe_allow_html=True)

        if st.button("Purge Session History"):
            repo.clear_session(session_id)
            st.rerun()