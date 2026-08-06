import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import uuid
import streamlit as st
# ... rest of your existing imports stay the same

import uuid
import streamlit as st

from app.ui.layout import configure_page
from app.ui.sidebar import render_sidebar
from app.ui.chat_view import render_history
from app.repositories.sqlite_repo import SQLiteChatRepository
from app.services.chat_service import stream_response
from app.models.schemas import Message
from app.core.security import sanitize_input, escape_for_display

configure_page()

repo = SQLiteChatRepository()

# Per-browser-session ID — this is what fixes the shared-history bug from Module 3
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

session_id = st.session_state.session_id

render_sidebar(repo, session_id)

history = repo.load_messages(session_id)
render_history(history)

user_prompt = st.chat_input("Enter your query...")

if user_prompt:
    clean_input = sanitize_input(user_prompt)

    with st.chat_message("user", avatar="human"):
        st.markdown(
            f"<span style='color: #E2E8F0; font-weight: 300;'>{escape_for_display(clean_input)}</span>",
            unsafe_allow_html=True,
        )

    repo.save_message(session_id, Message(role="human", content=clean_input))

    with st.chat_message("assistant", avatar="assistant"):
        placeholder = st.empty()
        accumulated = ""
        for chunk in stream_response(history, clean_input):
            accumulated += chunk
            placeholder.markdown(
                f"<span style='color: #F8FAFC; font-weight: 300;'>{escape_for_display(accumulated)}</span>",
                unsafe_allow_html=True,
            )

    repo.save_message(session_id, Message(role="ai", content=accumulated))