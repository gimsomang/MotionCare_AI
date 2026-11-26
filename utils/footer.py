"""공통 하단 안내."""
import streamlit as st


def render_footer():
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 15px; color: #8293A5; font-size: 12px;">
        <b>MotionCare AI</b><br>
        SMART REHABILITATION CARE<br><br>
        본 서비스는 교육 및 건강 정보 제공을 위한 참고용 도구입니다.<br>
        실제 운동 처방은 의료 전문가의 평가를 바탕으로 이루어져야 합니다.
    </div>
    """, unsafe_allow_html=True)