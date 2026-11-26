
"""운동 기능 분석 페이지."""
import streamlit as st
from pathlib import Path
from data.exercise_data import EXERCISES


def render():
    st.markdown(
        '<div class="main-title">운동 기능 분석</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        '운동에 참여하는 근육과 관절의 기능을 이해해 보세요.'
        '</div>',
        unsafe_allow_html=True
    )

    exercise_names = [
        exercise["korean"] for exercise in EXERCISES
    ]

    selected_exercise = st.selectbox(
        "분석할 운동을 선택하세요.",
        exercise_names
    )

    exercise = next(
        item for item in EXERCISES
        if item["korean"] == selected_exercise
    )

    st.markdown("---")

    st.markdown(f"## {exercise['korean']}")
    st.caption(exercise["name"])

    st.markdown("### ① 운동의 기본 정보")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>📍 운동 부위</h3>
        </div>
        """, unsafe_allow_html=True)

        st.write(exercise["body"])

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🔄 관절 움직임</h3>
        </div>
        """, unsafe_allow_html=True)

        st.write(exercise["joint"])

    st.markdown("---")
    st.markdown("### ② 인체 근육 위치")

    muscle_image = Path("assets/muscle_anatomy.png")

    if muscle_image.exists():
        st.image(
            str(muscle_image),
            caption="앞면과 뒷면의 주요 근육 위치 - 교육용 해부학 이미지",
            use_container_width=True
        )
    else:
        st.warning(
            "assets/muscle_anatomy.png 파일을 추가하면 "
            "인체 근육 모형이 표시됩니다."
        )

    st.info(
        "이미지의 강조 표시는 주요 근육군의 대략적인 위치를 "
        "보여주는 교육용 자료입니다. 개별 근육의 정확한 경계와 "
        "실제 활성도까지 나타내는 것은 아닙니다."
    )

    st.markdown("### ③ 사용 근육 분석")

    muscle1, muscle2, muscle3 = st.columns(3)

    with muscle1:
        st.markdown("""
        <div class="info-card">
            <h3>🔴 주동근</h3>
            <p>운동의 주된 움직임을 만들어 내는 근육</p>
        </div>
        """, unsafe_allow_html=True)

        st.success(exercise["agonist"])

    with muscle2:
        st.markdown("""
        <div class="info-card">
            <h3>🟠 협력근</h3>
            <p>주동근의 움직임을 보조하는 근육</p>
        </div>
        """, unsafe_allow_html=True)

        st.warning(exercise["synergist"])

    with muscle3:
        st.markdown("""
        <div class="info-card">
            <h3>🔵 안정근</h3>
            <p>신체와 관절의 안정성을 유지하는 근육</p>
        </div>
        """, unsafe_allow_html=True)

        st.info(exercise["stabilizer"])

    st.markdown("---")
    st.markdown("### ④ 기능적 운동 분석")

    st.markdown(f"""
    <div class="info-card">
        <h3>운동의 기능적 목적</h3>
        <p>{exercise['function']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ⑤ 운동 수행 방법")

    st.write(exercise["method"])

    st.warning(
        f"주의사항: {exercise['caution']}"
    )

    if st.button(
        "이 운동을 루틴에 추가하기",
        type="primary",
        use_container_width=True
    ):

        if exercise not in st.session_state.recommended_exercises:
            st.session_state.recommended_exercises.append(exercise)

        st.success("운동이 루틴 목록에 추가되었습니다.")
