
"""운동별 유튜브 영상 링크 버튼."""

import streamlit as st


def render_exercise_video(exercise, key=None):
    # 운동 데이터에서 영상 주소 가져오기
    video_url = (exercise.get("video_url") or "").strip()

    # 영상 주소가 없는 경우
    if not video_url:
        st.info("운동 영상이 아직 등록되지 않았습니다.")
        return

    # 유튜브 주소 형식 확인
    if not (
        video_url.startswith("https://www.youtube.com/")
        or video_url.startswith("https://youtube.com/")
        or video_url.startswith("https://youtu.be/")
    ):
        st.warning("등록된 영상 주소의 형식을 확인해 주세요.")
        return

    # 버튼 디자인
    st.markdown(
        """
        <style>
        div[data-testid="stLinkButton"] a {
            background: linear-gradient(
                135deg,
                #667eea 0%,
                #764ba2 50%,
                #ed6ea0 100%
            ) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            text-decoration: none !important;
            padding: 12px 20px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.25);
        }

        div[data-testid="stLinkButton"] a:hover {
            background: linear-gradient(
                135deg,
                #4facfe 0%,
                #667eea 50%,
                #764ba2 100%
            ) !important;
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        }

        div[data-testid="stLinkButton"] a p {
            color: white !important;
            font-weight: 700 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # 유튜브 영상 버튼 생성
    st.link_button(
        "▶ 내 채널에서 운동 영상 보기",
        video_url,
        use_container_width=True,
        key=key,
    )
