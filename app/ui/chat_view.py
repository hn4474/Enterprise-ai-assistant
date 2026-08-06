import streamlit as st
from typing import List
from app.models.schemas import Message
from app.core.security import escape_for_display


def render_history(messages: List[Message]):
    if not any(m.role in ("human", "ai") for m in messages):
        st.markdown(
            """
            <div class="ent-empty">
                <div class="ent-empty-glyph">✦</div>
                <div class="ent-empty-title">How can I help you today?</div>
                <div class="ent-empty-sub">Start a conversation below. Set a system prompt in the sidebar to steer the model.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    for msg in messages:
        if msg.role == "human":
            with st.chat_message("user", avatar="human"):
                st.markdown(
                    f"<span style='color: #E2E8F0; font-weight: 300;'>{escape_for_display(msg.content)}</span>",
                    unsafe_allow_html=True,
                )
        elif msg.role == "ai":
            with st.chat_message("assistant", avatar="assistant"):
                st.markdown(
                    f"<span style='color: #F8FAFC; font-weight: 300;'>{escape_for_display(msg.content)}</span>",
                    unsafe_allow_html=True,
                )