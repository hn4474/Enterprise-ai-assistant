import streamlit as st
from app.ui.theme import PREMIUM_CSS


def configure_page():
    st.set_page_config(
        page_title="Enterprise AI Assistant",
        layout="centered",
        initial_sidebar_state="expanded",
    )
    st.markdown(PREMIUM_CSS, unsafe_allow_html=True)
    st.markdown(
        """
        <div class="ent-brand">
            <div class="ent-mark">E</div>
            <h1 class="ent-title">Enterprise AI</h1>
            <p class="ent-subtitle"><span class="ent-dot"></span>Secure Language Model Interface</p>
        </div>
        """,
        unsafe_allow_html=True,
    )