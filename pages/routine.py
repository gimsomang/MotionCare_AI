
"""운동 루틴 생성 페이지."""

import streamlit as st

from utils.exercise_video import render_exercise_video


def render():

    # ==================================================
    # 페이지 제목
    # ==================================================

    st.markdown(
        '<div class="main-title">운동 루틴 생성</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        '추천된 운동을 바탕으로 나만의 운동 계획을 확인하세요.'
        '</div>',
        unsafe_allow_html=True
    )

    # ==================================================
    # 추천 운동 및 사용자 정보 불러오기
    # ==================================================

    exercises = st.session_state.get(
        "recommended_exercises",
        []
    )

    profile = st.session_state.get(
        "user_profile",
        {}
    )

    # 루틴 기록 초기화
    if "routine_history" not in st.session_state:
        st.session_state.routine_history = []

    # 루틴 생성 상태 초기화
    if "routine_generated" not in st.session_state:
        st.session_state.routine_generated = False

    # ==================================================
    # 추천 운동이 없는 경우
    # ==================================================

    if not exercises:

        st.info(
            "아직 생성된 운동 루틴이 없습니다. "
            "먼저 질환별 운동 추천을 진행해 주세요."
        )

        if st.button(
            "질환별 운동 추천으로 이동하기",
            type="primary"
        ):

            st.session_state.nav_page = "질환별 운동 추천"
            st.rerun()

    # ==================================================
    # 추천 운동이 있는 경우
    # ==================================================

    else:

        st.markdown("### 나의 운동 정보")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "신체 상태",
                profile.get("condition", "직접 선택")
            )

        with col2:

            st.metric(
                "운동 목표",
                profile.get("goal", "개별 운동")
            )

        with col3:

            st.metric(
                "추천 운동 수",
                f"{len(exercises)}개"
            )

        # --------------------------------------------------
        # 운동 강도 설정
        # --------------------------------------------------

        st.markdown("---")
        st.markdown("### 운동 강도 설정")

        sets = st.select_slider(
            "운동 세트 수",
            options=[1, 2, 3, 4],
            value=2
        )

        st.caption(
            "반복 횟수는 각 운동의 기본 권장값을 참고하세요. "
            "실제 강도는 개인의 상태에 따라 조절해야 합니다."
        )

        # --------------------------------------------------
        # 운동 루틴 생성 버튼
        # --------------------------------------------------

        if st.button(
            "운동 루틴 생성하기",
            type="primary",
            use_container_width=True
        ):

            st.session_state.routine_generated = True

            st.session_state.routine_history.append({
                "condition": profile.get(
                    "condition",
                    "개별 운동"
                ),
                "goal": profile.get(
                    "goal",
                    "기능 향상"
                ),
                "exercise_count": len(exercises),
                "sets": sets
            })

        # ==================================================
        # 생성된 운동 루틴 출력
        # ==================================================

        if st.session_state.routine_generated:

            st.markdown("---")

            st.success("운동 루틴이 생성되었습니다!")

            st.markdown("### 나의 맞춤 운동 루틴")

            for index, exercise in enumerate(exercises):

                with st.container(border=True):

                    # --------------------------------------
                    # 운동 이름
                    # --------------------------------------

                    st.markdown(
                        f"### {index + 1}. "
                        f"{exercise.get('korean', '운동')}"
                    )

                    # --------------------------------------
                    # 운동 정보
                    # --------------------------------------

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write(
                            f"**세트:** {sets}세트"
                        )

                        st.text(
    f"반복/유지: {exercise.get('reps') or '정보 없음'}"
)

                    with col2:

                        st.write(
                            f"**주요 근육:** "
                            f"{exercise.get('agonist', '정보 없음')}"
                        )

                        st.write(
                            f"**운동 부위:** "
                            f"{exercise.get('body', '정보 없음')}"
                        )

                    # --------------------------------------
                    # 운동 방법
                    # --------------------------------------

                    st.markdown("#### 📝 운동 방법")

                    st.write(
                        exercise.get(
                            "method",
                            "운동 방법 설명이 아직 등록되지 않았습니다."
                        )
                    )

                    # --------------------------------------
                    # 유튜브 운동 영상 연결
                    # --------------------------------------

                    st.markdown("#### 🎬 운동 시범 영상")

                    render_exercise_video(
                        exercise,
                        key=f"routine_video_{index}"
                    )

                    # --------------------------------------
                    # 운동 주의사항
                    # --------------------------------------

                    caution = exercise.get("caution")

                    if caution:

                        st.warning(
                            f"⚠️ 주의사항: {caution}"
                        )

            # ==================================================
            # 전체 운동 순서
            # ==================================================

            st.markdown("---")
            st.markdown("### 📋 운동 순서")

            for index, exercise in enumerate(exercises):

                st.write(
                    f"{index + 1}. "
                    f"{exercise.get('korean', '운동')}"
                )

            st.info(
                "운동 중 통증이 증가하면 즉시 중단하세요. "
                "이 루틴은 개인 평가를 대체하지 않습니다."
            )
