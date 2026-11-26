
"""공통 화면 스타일 - 밝은 재활 클리닉 테마."""
import streamlit as st


def apply_style():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Noto Sans KR', sans-serif;
        color: #263B53;
    }

    .stApp {
        background: #F7FAFF;
    }

    section[data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #E5EDF8;
    }

    section[data-testid="stSidebar"] * {
        color: #263B53;
    }

    section[data-testid="stSidebar"] [data-testid="stRadio"] label {
        font-weight: 600;
    }

    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #173B68;
        margin-bottom: 5px;
    }

    .sub-title {
        color: #71839B;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .hero {
        background: linear-gradient(120deg, #EAF3FF, #F2FAFF);
        padding: 32px;
        border-radius: 20px;
        color: #173B68;
        border: 1px solid #DCEBFA;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: #174A83;
        font-size: 34px;
        font-weight: 800;
    }

    .hero p {
        color: #526B87;
        font-size: 16px;
        line-height: 1.8;
    }

    .info-card {
        background: #FFFFFF;
        border: 1px solid #E3ECF6;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 15px;
        box-shadow: 0 3px 12px rgba(40, 80, 130, 0.04);
    }

    .info-card h3 {
        color: #173B68;
        font-size: 19px;
    }

    .info-card p {
        color: #71839B;
        font-size: 14px;
        line-height: 1.7;
    }

    .section-title {
        color: #173B68;
        font-size: 23px;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    .small-label {
        color: #71839B;
        font-size: 13px;
    }

    .exercise-card {
        background: #FFFFFF;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #E2EAF2;
        margin-bottom: 15px;
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
        border: 1px solid #D5E5F7;
    }

    .stButton > button[kind="primary"] {
        background: #3478D4;
        color: white;
        border: none;
    }

    .stButton > button:hover {
        border-color: #3478D4;
        color: #245FAE;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E5EDF5;
        padding: 15px;
        border-radius: 12px;
    }

    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    div[data-baseweb="select"] > div {
        background-color: #FFFFFF;
        border-radius: 9px;
    }

    hr {
        border-color: #E2EAF2;
    }
    </style>
    """, unsafe_allow_html=True)
