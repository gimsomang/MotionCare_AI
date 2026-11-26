"""운동 가이드 페이지."""
import streamlit as st
from data.exercise_data import EXERCISES


def render():
        st.markdown('<div class="main-title">운동 가이드</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub-title">안전하고 올바른 운동을 위한 기본 지침입니다.</div>', unsafe_allow_html=True)

        st.markdown("### ① 운동 전 확인사항")

        before_items = [
            "현재 통증 정도와 신체 상태 확인하기",
            "운동을 수행할 수 있는 공간 확보하기",
            "무리하지 않는 범위에서 운동 시작하기",
            "운동 전 가벼운 준비 운동 실시하기",
            "수술 직후이거나 운동 제한이 있다면 전문가에게 확인하기"
        ]

        for item in before_items:
            st.checkbox(item, key=f"before_{item}")

        st.markdown("---")
        st.markdown("### ② 올바른 운동 원칙")

        principles = [
            ("점진성의 원리", "처음부터 높은 강도로 운동하지 않고 점차 운동량을 증가시킨다."),
            ("개별성의 원리", "사람마다 다른 신체 상태와 기능 수준을 고려한다."),
            ("특이성의 원리", "운동 목표와 필요한 기능에 맞는 운동을 선택한다."),
            ("규칙성의 원리", "적절한 휴식과 함께 규칙적으로 운동을 실시한다.")
        ]

        for title, description in principles:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.write(description)

        st.markdown("---")
        st.markdown("### ③ 운동 중단이 필요한 위험 신호")

        st.error("""
        다음과 같은 증상이 발생하면 운동을 즉시 중단하고 적절한 의료 평가를 받으세요.

        - 갑작스럽고 심한 통증
        - 새롭게 발생한 마비 또는 근력 저하
        - 심한 어지럼증이나 실신
        - 흉통 또는 호흡곤란
        - 심하게 증가하는 부종
        """)

        st.markdown("---")
        st.markdown("### ④ 전문가 상담이 필요한 경우")

        st.warning("""
        - 수술 직후 회복 과정에 있는 경우
        - 골절이나 심한 인대 손상이 의심되는 경우
        - 기존 질환으로 운동 제한을 받은 경우
        - 운동 후 통증이 지속적으로 악화되는 경우

        본 앱은 건강 정보 및 운동 교육을 제공하며, 의료진의 진단과 치료를 대체하지 않습니다.
        """)


    # ==========================================
