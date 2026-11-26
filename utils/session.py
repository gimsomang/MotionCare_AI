"""Streamlit 세션 상태 초기화."""
import streamlit as st


def initialize_session():
    defaults = {
        "nav_page": "Home",
        "user_profile": {},
        "recommended_exercises": [],
        "routine_generated": False,
        "routine_history": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
