
"""질환별 운동 추천 페이지."""

import streamlit as st

from utils.recommendation import (
    CONDITION_OPTIONS,
    GOAL_OPTIONS,
    PAIN_AREA_OPTIONS,
    EQUIPMENT_OPTIONS,
    recommend_exercises,
)
from utils.exercise_video import render_exercise_video


def render():
    # --------------------------------------------------
    # 페이지 제목
    # --------------------------------------------------
    st.markdown(
        '<div class="main-title">질환별 운동 추천</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sub-title">'
        '나의 신체 상태와 운동 목표를 입력하면 '
        'PDF 기반 운동 데이터에서 적합한 운동을 추천합니다.'
        '</div>',
        unsafe_allow_html=True,
    )

    # --------------------------------------------------
    # ① 기본 신체 정보
    # --------------------------------------------------
    st.markdown("### ① 기본 신체 정보")

    col1, col2 = st.columns(2)

    with col1:
        condition = st.selectbox(
            "질환 또는 신체 상태",
            CONDITION_OPTIONS,
            key="recommend_condition",
        )

    with col2:
        pain_area = st.selectbox(
            "주요 불편 부위",
            PAIN_AREA_OPTIONS,
            key="recommend_pain_area",
        )

    # --------------------------------------------------
    # ② 운동 목표 및 사용 가능한 도구
    # --------------------------------------------------
    st.markdown("### ② 운동 목표")

    col1, col2 = st.columns(2)

    with col1:
        goal = st.selectbox(
            "원하는 운동 목표",
            GOAL_OPTIONS,
            key="recommend_goal",
        )

    with col2:
        available_equipment = st.multiselect(
            "사용 가능한 운동 도구 (여러 개 선택)",
            EQUIPMENT_OPTIONS,
            default=["도구 없음"],
            key="recommend_equipment",
            help="밴드, 수건, 폼롤러 등 실제로 사용할 수 있는 도구를 모두 선택하세요.",
        )

    # --------------------------------------------------
    # ③ 통증 및 안전 확인
    # --------------------------------------------------
    st.markdown("### ③ 통증 및 안전 확인")

    pain_level = st.slider(
        "현재 통증 정도 (0~10)",
        min_value=0,
        max_value=10,
        value=2,
        key="recommend_pain_level",
    )

    danger_sign = st.checkbox(
        "심한 통증, 갑작스러운 마비나 근력 저하, "
        "흉통, 호흡곤란 등의 위험 신호가 있습니다.",
        key="recommend_danger_sign",
    )

    st.info(
        "위험 신호가 있거나 증상이 갑자기 악화된 경우에는 "
        "운동보다 의료진의 평가가 우선입니다. "
        "후천성 사경, 특히 소아 사경은 원인과 연령에 따른 "
        "전문가 평가 및 개별 조정이 필요합니다."
    )

    # --------------------------------------------------
    # 맞춤 운동 분석 및 추천
    # --------------------------------------------------
    if st.button(
        "맞춤 운동 분석 및 추천하기",
        type="primary",
        use_container_width=True,
    ):
        st.session_state["user_profile"] = {
            "condition": condition,
            "pain_area": pain_area,
            "goal": goal,
            "equipment": available_equipment,
            "pain_level": pain_level,
            "danger_sign": danger_sign,
        }

        if danger_sign:
            st.session_state["recommended_exercises"] = []
            st.session_state["routine_generated"] = False
            st.session_state["current_routine"] = None

            st.error(
                "위험 신호가 확인되었습니다. "
                "운동을 시작하지 말고 의료기관에서 평가를 받으세요."
            )

        elif pain_level >= 7:
            st.session_state["recommended_exercises"] = []
            st.session_state["routine_generated"] = False
            st.session_state["current_routine"] = None

            st.warning(
                "통증 수준이 높습니다. "
                "운동 추천보다 의료진의 평가를 먼저 받는 것이 안전합니다."
            )

        else:
            result = recommend_exercises(
                condition=condition,
                goal=goal,
                equipment=available_equipment,
                pain_area=pain_area,
                limit=8,
            )

            st.session_state["recommended_exercises"] = result
            st.session_state["routine_generated"] = False
            st.session_state["current_routine"] = None

            if result:
                st.success(
                    f"분석이 완료되었습니다. {len(result)}개 운동을 찾았습니다."
                )
            else:
                st.warning(
                    "선택한 상태와 사용 가능한 도구 조건에 맞는 운동이 없습니다. "
                    "사용 가능한 도구를 다시 확인해 주세요."
                )

    # --------------------------------------------------
    # 추천 운동 결과
    # --------------------------------------------------
    recommended_exercises = st.session_state.get(
        "recommended_exercises",
        [],
    )

    profile = st.session_state.get("user_profile", {})

    # 현재 선택과 마지막 분석 조건이 같은지 확인
    same_selection = (
        profile.get("condition") == condition
        and profile.get("goal") == goal
        and profile.get("pain_area") == pain_area
        and profile.get("equipment") == available_equipment
        and profile.get("pain_level") == pain_level
        and profile.get("danger_sign") == danger_sign
    )

    # --------------------------------------------------
    # 추천 운동 목록 출력
    # --------------------------------------------------
    if recommended_exercises and same_selection:
        st.markdown("---")
        st.markdown("### 추천 결과")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "선택 상태",
                profile.get("condition", "-"),
            )

        with col2:
            st.metric(
                "운동 목표",
                profile.get("goal", "-"),
            )

        with col3:
            st.metric(
                "통증 수준",
                f'{profile.get("pain_level", "-")}/10',
            )

        st.markdown("---")
        st.markdown("### 🏋️ 추천 운동 목록")

        st.caption(
            "선택한 상태와 일치하고, 선택한 도구로 수행할 수 있는 운동을 표시합니다. "
            "운동별 방법과 주의사항을 확인한 뒤 수행하세요."
        )

        # --------------------------------------------------
        # 개별 운동 정보 출력
        # --------------------------------------------------
        for index, exercise in enumerate(recommended_exercises):
            with st.container(border=True):

                st.markdown(
                    f"### {index + 1}. "
                    f"{exercise.get('korean', '운동')} "
                    f"({exercise.get('name', '')})"
                )

                st.write(
                    f"**운동 부위:** {exercise.get('body', '정보 없음')}"
                )

                st.write(
                    f"**운동 목적:** {exercise.get('function', '정보 없음')}"
                )

                st.write(
                    f"**주요 근육:** {exercise.get('agonist', '정보 없음')}"
                )

                st.write(
                    f"**협력근:** {exercise.get('synergist', '정보 없음')}"
                )

                st.write(
                    f"**안정화근:** {exercise.get('stabilizer', '정보 없음')}"
                )

                st.write(
                    f"**관절 움직임:** {exercise.get('joint', '정보 없음')}"
                )

                required_tools = exercise.get("required_equipment", [])

                if required_tools:
                    st.write(
                        f"**필수 도구:** {', '.join(required_tools)}"
                    )
                else:
                    st.write("**필수 도구:** 별도 도구 없음")

                # 운동 방법
                st.markdown("#### 📝 운동 방법")

                st.write(
                    exercise.get(
                        "method",
                        "운동 방법 설명이 아직 등록되지 않았습니다.",
                    )
                )

                # 운동 영상
                st.markdown("#### 🎬 운동 시범 영상")

                render_exercise_video(
                    exercise,
                    key=f"recommend_{index}",
                )

                # 주의사항
                caution = exercise.get("caution")

                if caution:
                    st.warning(f"⚠️ 주의사항: {caution}")

                # 권장 세트
                if exercise.get("sets"):
                    st.text(
                        f"권장 세트: {exercise['sets']}세트"
                    )

                # 권장 반복 및 유지 시간
                if exercise.get("reps"):
                    st.text(
                        f"권장 반복/유지: {exercise['reps']}"
                    )
                else:
                    st.text("권장 반복/유지: 정보 없음")

        # --------------------------------------------------
        # 운동 루틴 생성
        # --------------------------------------------------
        st.markdown("---")
        st.markdown("### 📋 다음 단계")

        st.write(
            "추천된 운동을 바탕으로 나만의 운동 루틴을 생성할 수 있습니다."
        )

        if st.button(
            "추천 운동으로 루틴 생성하기",
            type="primary",
            use_container_width=True,
        ):
            st.session_state["nav_page"] = "운동 루틴 생성"
            st.rerun()
