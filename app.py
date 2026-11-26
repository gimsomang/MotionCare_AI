
"""MotionCare AI 메인 애플리케이션."""

import streamlit as st

from utils.style import apply_style
from utils.session import initialize_session
from utils.navigation import render_sidebar
from utils.footer import render_footer

from pages.home import render as render_home
from pages.disease_info import render as render_disease_info
from pages.exercise_recommend import render as render_exercise_recommend
from pages.functional_analysis import render as render_functional_analysis
from pages.routine import render as render_routine
from pages.guide import render as render_guide


def main():
    st.set_page_config(
        page_title="MotionCare AI",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    apply_style()
    initialize_session()

    page = render_sidebar()

    page_renderers = {
        "Home": render_home,
        "질환 소개": render_disease_info,
        "질환별 운동 추천": render_exercise_recommend,
        "운동 기능 분석": render_functional_analysis,
        "운동 루틴 생성": render_routine,
        "운동 가이드": render_guide,
    }

    page_renderers[page]()

    render_footer()


if __name__ == "__main__":
    main()
