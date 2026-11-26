
"""질환 소개 페이지."""

from pathlib import Path

import streamlit as st


# 프로젝트의 assets 폴더 경로
BASE_DIR = Path(__file__).resolve().parent.parent
ASSET_DIR = BASE_DIR / "assets"


# 질환.txt에 정리된 내용
DISEASES = [
    {
        "name": "어깨 충돌 중후군",
        "image": "shoulder_impingement.jpg",
        "cause": [
            "장시간 컴퓨터 사용",
            "무거운 가방 한쪽으로 매기",
        ],
        "muscles": [
            "회전근개",
            "어깨세모근",
            "전거근",
        ],
    },
    {
        "name": "거북목 중후군",
        "image": "forward_head.jpg",
        "cause": [
            "스마트폰 장시간 시청",
            "과도하게 높은 배개 사용",
        ],
        "muscles": [
            "상부 목 폄근",
            "목빗근",
            "위등세모근",
            "큰/작은가슴근",
        ],
    },
    {
        "name": "익상견갑",
        "image": "winged_scapula.jpg",
        "cause": [
            "장시간 구부정하게 앉기",
            "무거운 가방 매기",
        ],
        "muscles": [
            "목빗근",
            "앞톱니근",
            "위등세모근",
            "아래등세모근",
            "중간등새모근",
        ],
    },
    {
        "name": "후천성 사경",
        "image": "torticollis.png",
        "cause": [
            "난산",
            "근육의 혈관 장애",
        ],
        "muscles": [
            "회전근개",
            "어깨세모근",
            "전거근",
        ],
    },
]


def show_list(title, items):
    """항목을 목록으로 표시."""
    st.markdown(f"**{title}**")

    for item in items:
        st.markdown(f"- {item}")


def show_basic_disease(disease, index):
    """일반 질환 소개."""

    st.markdown("---")
    st.markdown(f"## {index}. {disease['name']}")

    image_path = ASSET_DIR / disease["image"]

    if image_path.exists():
        st.image(str(image_path), use_container_width=True)
    else:
        st.warning(f"이미지를 찾을 수 없습니다: {disease['image']}")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            show_list("주요 원인", disease["cause"])

    with col2:
        with st.container(border=True):
            show_list("관련 근육", disease["muscles"])


def show_crossed_syndrome():
    """상하지교차증후군 소개."""

    st.markdown("---")
    st.markdown("## 5. 상하지교차증후군")
    st.caption("Upper & Lower Crossed Syndrome")

    image_path = ASSET_DIR / "crossed_syndrome.jpg"

    if image_path.exists():
        st.image(str(image_path), use_container_width=True)
    else:
        st.warning("상하지교차증후군 이미지를 찾을 수 없습니다.")

    st.markdown("### 질환 설명")
    st.write(
        "상하지교차증후군은 상체(목·어깨)와 하체(골반·허리)의 "
        "근육 불균형으로 인해 특정 자세 패턴과 통증이 나타나는 "
        "근골격계 이상을 말합니다."
    )

    # 상지교차증후군
    st.markdown("---")
    st.markdown("### ① 상지교차증후군")
    st.caption("Upper Crossed Syndrome, UCS")

    st.markdown("**특징**")
    st.write(
        "목·어깨 부위 근육 불균형으로 고개가 앞으로 나와, "
        "어깨가 말려, 등이 둥글게 굽는 거북목·라운드숄더·"
        "흉추 후만 자세"
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            show_list(
                "긴장된 근육",
                ["상부 승모근", "견갑거근", "대·소흉근"],
            )

    with col2:
        with st.container(border=True):
            show_list(
                "약해진 근육",
                [
                    "심부 목굽힘근",
                    "하부 승모근",
                    "전거근",
                    "중부 승모근",
                ],
            )

    col3, col4 = st.columns(2)

    with col3:
        with st.container(border=True):
            show_list(
                "원인",
                [
                    "장시간 컴퓨터·스마트폰 사용",
                    "운동 부족",
                    "잘못된 자세·사용 패턴",
                ],
            )

    with col4:
        with st.container(border=True):
            show_list(
                "증상",
                [
                    "목·어깨 통증",
                    "두통",
                    "어깨 충돌 증후군",
                    "척추 압력 분포 변화로 디스크 위험 증가",
                ],
            )

    # 하지교차증후군
    st.markdown("---")
    st.markdown("### ② 하지교차증후군")
    st.caption("Lower Crossed Syndrome, LCS")

    st.markdown("**특징**")
    st.write(
        "골반 전방경사(전방 tilt)와 "
        "요추 과도한 전방만곡(lordosis)"
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            show_list(
                "긴장된 근육",
                ["장요근(Q-muscle)", "등허리근"],
            )

    with col2:
        with st.container(border=True):
            show_list(
                "약해진 근육",
                ["복근", "대·소둔근"],
            )

    col3, col4 = st.columns(2)

    with col3:
        with st.container(border=True):
            show_list(
                "원인",
                [
                    "허리와 골반 근육 불균형",
                    "자세·운동 부재",
                ],
            )

    with col4:
        with st.container(border=True):
            show_list(
                "증상",
                [
                    "허리 아픔",
                    "무릎 안으로 쏠림",
                    "발목 안정성 저하",
                ],
            )


def render():
    """질환 소개 페이지 실행."""

    st.title("질환 소개")
    st.write(
        "대표적인 근골격계 질환과 자세 불균형의 "
        "원인 및 관련 근육을 살펴보세요."
    )

    st.info(
        "아래 내용은 제공된 질환 소개 자료를 바탕으로 구성했습니다. "
        "개인의 진단이나 치료를 대신하지 않습니다."
    )

    for index, disease in enumerate(DISEASES, start=1):
        show_basic_disease(disease, index)

    show_crossed_syndrome()

    st.markdown("---")
    st.caption("MotionCare AI | 질환 정보 학습 자료")
