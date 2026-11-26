
"""사이드바 메뉴 및 페이지 이동."""

import streamlit as st


PAGES = [
    "Home",
    "질환 소개",
    "질환별 운동 추천",
    "운동 기능 분석",
    "운동 루틴 생성",
    "운동 가이드",
]


def render_sidebar():
    st.sidebar.markdown("""
    <div style="padding: 15px 5px 25px 5px;">
        <div style="font-size: 27px; font-weight: 800;">🏥 MotionCare AI</div>
        <div style="font-size: 12px; color: #B9DCE9;">SMART REHABILITATION CARE</div>
    </div>
    """, unsafe_allow_html=True)

    current_page = st.session_state.get("nav_page", "Home")

    if current_page not in PAGES:
        current_page = "Home"

    selected_page = st.sidebar.radio(
        "MENU",
        PAGES,
        index=PAGES.index(current_page),
        key="sidebar_navigation",
    )

    st.session_state.nav_page = selected_page

    st.sidebar.markdown("---")
    st.sidebar.caption("MotionCare AI | Rehabilitation Assistant")
    st.sidebar.caption("운동 추천은 교육용 참고 정보입니다.")

    return selected_page
