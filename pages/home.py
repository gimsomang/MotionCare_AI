
"""Home 페이지."""

import streamlit as st
from pathlib import Path
from PIL import Image, UnidentifiedImageError

from data.exercise_data import EXERCISES


def render():

    # ==========================================
    # 1. 상단 메인 배너
    # ==========================================

    col1, col2 = st.columns(
        [1, 1.15],
        gap="large"
    )

    # ------------------------------------------
    # 왼쪽: 감성적인 재활 소개 문구
    # ------------------------------------------

    with col1:

        st.html("""
        <div style="
            min-height: 530px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 25px 15px 25px 5px;
            font-family: sans-serif;
        ">

            <div style="
                color: #3478D4;
                font-size: 15px;
                font-weight: 800;
                letter-spacing: 2px;
                margin-bottom: 35px;
            ">
                SMART REHABILITATION CARE
            </div>

            <div style="
                color: #173B68;
                font-size: 37px;
                font-weight: 900;
                line-height: 1.55;
                letter-spacing: -1.5px;
                word-break: keep-all;
                margin-bottom: 28px;
            ">
                작은 움직임이 모여<br>
                더 큰 회복을 만듭니다.
            </div>

            <div style="
                color: #526B87;
                font-size: 18px;
                font-weight: 500;
                line-height: 2;
                word-break: keep-all;
                margin-bottom: 35px;
            ">
                회복은 완벽한 움직임이 아니라<br>
                다시 시작하려는 작은 용기에서 시작됩니다.
                <br><br>
                나의 몸을 이해하고,<br>
                나에게 맞는 움직임을 찾아가며,<br>
                건강한 일상으로 한 걸음씩 나아가세요.
            </div>

            <div style="
                border-left: 5px solid #5B9BE5;
                background: #EAF3FF;
                border-radius: 0 12px 12px 0;
                padding: 20px 22px;
                color: #285681;
                font-size: 19px;
                font-weight: 800;
                line-height: 1.8;
                word-break: keep-all;
            ">
                오늘의 작은 움직임이<br>
                내일의 건강한 일상을 만듭니다.
            </div>

        </div>
        """)

        # 맞춤 운동 추천 버튼
        if st.button(
            "맞춤 운동 추천 시작하기",
            type="primary",
            use_container_width=True
        ):
            st.session_state.nav_page = "질환별 운동 추천"
            st.rerun()

    # ------------------------------------------
    # 오른쪽: 재활 운동 이미지
    # ------------------------------------------

    with col2:

        hero_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "rehab_hero.jpg"
        )

        if hero_path.exists():

            try:
                with Image.open(hero_path) as img:
                    img.verify()

                st.image(
                    str(hero_path),
                    use_container_width=True
                )

            except (UnidentifiedImageError, OSError):
                st.warning(
                    "이미지 파일을 읽을 수 없습니다. "
                    "실제 JPG 이미지로 교체해 주세요."
                )

        else:
            st.info(
                "assets 폴더에 rehab_hero.jpg를 추가해 주세요."
            )

    # ==========================================
    # 2. 주요 기능 안내
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="section-title">무엇을 도와드릴까요?</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>🩺 질환별 운동 추천</h3>
            <p>
            나의 질환과 신체 상태, 통증 부위에 맞는
            운동을 추천합니다.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "질환별 운동 추천 시작하기",
            key="home_recommend",
            use_container_width=True
        ):
            st.session_state.nav_page = "질환별 운동 추천"
            st.rerun()

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>💪 운동 기능 분석</h3>
            <p>
            운동에 사용되는 근육과 관절의 움직임을
            기능적으로 분석합니다.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "운동 기능 분석 살펴보기",
            key="home_analysis",
            use_container_width=True
        ):
            st.session_state.nav_page = "운동 기능 분석"
            st.rerun()

    col3, col4 = st.columns(2)

    with col3:

        st.markdown("""
        <div class="info-card">
            <h3>📋 맞춤형 운동 루틴</h3>
            <p>
            나의 신체 상태에 맞는 운동을
            세트와 반복 횟수에 맞춰 구성합니다.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "운동 루틴 확인하기",
            key="home_routine",
            use_container_width=True
        ):
            st.session_state.nav_page = "운동 루틴 생성"
            st.rerun()

    with col4:

        st.markdown("""
        <div class="info-card">
            <h3>📖 운동 가이드</h3>
            <p>
            올바른 운동 자세와 주의사항을
            확인할 수 있습니다.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "운동 가이드 확인하기",
            key="home_guide",
            use_container_width=True
        ):
            st.session_state.nav_page = "운동 가이드"
            st.rerun()

    # ==========================================
    # 3. 핵심 서비스
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="section-title">MotionCare AI 핵심 서비스</div>',
        unsafe_allow_html=True
    )

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "운동 데이터베이스",
            f"{len(EXERCISES)}개"
        )

    with metric2:
        st.metric(
            "기능 분석 항목",
            "주동근 · 협력근 · 안정근"
        )

    with metric3:
        st.metric(
            "맞춤 운동 루틴",
            "최대 4개"
        )
