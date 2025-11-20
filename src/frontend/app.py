"""
AI 업무자동화 플랫폼 - Streamlit 프론트엔드
"""
import streamlit as st
import requests
import os
from datetime import datetime

# 페이지 설정
st.set_page_config(
    page_title="AI 업무자동화 플랫폼",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 백엔드 URL
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

# 사이드바
with st.sidebar:
    st.title("🤖 AI 업무자동화")
    st.markdown("---")

    # 네비게이션
    page = st.radio(
        "메뉴",
        [
            "🏠 대시보드",
            "📄 문서 자동화",
            "✉️ 이메일 자동화",
            "🔄 워크플로우 빌더",
            "📊 데이터 분석",
            "💬 AI 챗봇",
            "📚 지식 관리",
            "⚙️ 설정"
        ]
    )

    st.markdown("---")
    st.info("**v1.0.0**")

    # API 상태 확인
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        if response.status_code == 200:
            st.success("✅ API 연결됨")
        else:
            st.error("❌ API 오류")
    except:
        st.warning("⚠️ API 연결 불가")


# 메인 컨텐츠
if page == "🏠 대시보드":
    st.title("📊 대시보드")
    st.markdown("### AI 업무자동화 플랫폼에 오신 것을 환영합니다!")

    # 플랫폼 소개
    st.markdown("""
    이 플랫폼은 생성형 AI를 활용하여 반복적인 업무를 자동화하고 생산성을 향상시킵니다.

    **주요 기능:**
    - 📄 **문서 자동화**: 문서 요약, 번역, 생성
    - ✉️ **이메일 자동화**: 자동 응답, 드래프트 생성
    - 🔄 **워크플로우**: 비즈니스 프로세스 자동화
    - 📊 **데이터 분석**: AI 기반 인사이트 추출
    - 💬 **AI 챗봇**: 24/7 고객 지원
    - 📚 **지식 관리**: RAG 기반 Q&A 시스템
    """)

    # 통계 카드
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="총 작업 수",
            value="0",
            delta="+0"
        )

    with col2:
        st.metric(
            label="완료된 작업",
            value="0",
            delta="+0"
        )

    with col3:
        st.metric(
            label="절감 시간",
            value="0 시간",
            delta="+0"
        )

    with col4:
        st.metric(
            label="활성 워크플로우",
            value="0",
            delta="+0"
        )

    st.markdown("---")

    # 빠른 시작 가이드
    st.markdown("### 🚀 빠른 시작")

    tab1, tab2, tab3 = st.tabs(["시작하기", "튜토리얼", "API 문서"])

    with tab1:
        st.markdown("""
        #### 1단계: API 키 설정
        설정 메뉴에서 OpenAI 또는 Anthropic API 키를 설정하세요.

        #### 2단계: 첫 번째 작업 실행
        - 문서 자동화 메뉴에서 문서 요약 기능을 시도해보세요
        - 샘플 텍스트를 입력하고 "요약" 버튼을 클릭하세요

        #### 3단계: 워크플로우 만들기
        - 워크플로우 빌더에서 자동화 프로세스를 구성하세요
        - 템플릿 라이브러리에서 미리 만들어진 워크플로우를 사용할 수 있습니다
        """)

    with tab2:
        st.markdown("""
        #### 비디오 튜토리얼
        - [문서 자동화 시작하기](#)
        - [워크플로우 빌더 사용법](#)
        - [AI 챗봇 구성하기](#)
        """)
        st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

    with tab3:
        st.markdown("""
        #### API 엔드포인트

        백엔드 API 문서는 다음 링크에서 확인할 수 있습니다:
        - [Swagger UI]({}/docs)
        - [ReDoc]({}/redoc)

        **주요 엔드포인트:**
        - `GET /api/v1/documents` - 문서 목록
        - `POST /api/v1/documents/summarize` - 문서 요약
        - `POST /api/v1/emails/draft` - 이메일 작성
        - `GET /api/v1/workflows` - 워크플로우 목록
        """.format(BACKEND_URL, BACKEND_URL))

    # API 정보 표시
    try:
        response = requests.get(f"{BACKEND_URL}/api/v1/info", timeout=5)
        if response.status_code == 200:
            info = response.json()

            st.markdown("---")
            st.markdown("### 🔧 플랫폼 정보")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**지원 기능:**")
                for feature in info.get("features", []):
                    st.markdown(f"- {feature}")

            with col2:
                st.markdown("**사용 가능한 AI 모델:**")
                for model in info.get("available_models", []):
                    st.markdown(f"- {model}")
    except:
        pass

elif page == "📄 문서 자동화":
    st.title("📄 문서 자동화")
    st.markdown("AI를 활용한 문서 처리 자동화")

    tab1, tab2, tab3 = st.tabs(["문서 요약", "문서 번역", "문서 생성"])

    with tab1:
        st.markdown("### 문서 요약")
        text_input = st.text_area("요약할 텍스트를 입력하세요", height=200)

        col1, col2 = st.columns(2)
        with col1:
            summary_length = st.select_slider(
                "요약 길이",
                options=["짧게", "중간", "상세"]
            )
        with col2:
            language = st.selectbox(
                "언어",
                ["한국어", "영어", "일본어", "중국어"]
            )

        if st.button("요약 생성", type="primary"):
            if text_input:
                with st.spinner("요약 생성 중..."):
                    st.info("⚠️ 이 기능은 아직 구현 중입니다. API를 연동해주세요.")
            else:
                st.warning("텍스트를 입력해주세요.")

    with tab2:
        st.markdown("### 문서 번역")
        st.info("⚠️ 이 기능은 곧 출시됩니다.")

    with tab3:
        st.markdown("### 문서 생성")
        st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "✉️ 이메일 자동화":
    st.title("✉️ 이메일 자동화")
    st.markdown("AI 기반 이메일 작성 및 자동 응답")
    st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "🔄 워크플로우 빌더":
    st.title("🔄 워크플로우 빌더")
    st.markdown("드래그 앤 드롭으로 자동화 워크플로우 구성")
    st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "📊 데이터 분석":
    st.title("📊 데이터 분석")
    st.markdown("AI 기반 데이터 분석 및 인사이트 추출")
    st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "💬 AI 챗봇":
    st.title("💬 AI 챗봇")
    st.markdown("24/7 AI 기반 대화형 지원")
    st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "📚 지식 관리":
    st.title("📚 지식 관리")
    st.markdown("RAG 기반 문서 검색 및 Q&A 시스템")
    st.info("⚠️ 이 기능은 곧 출시됩니다.")

elif page == "⚙️ 설정":
    st.title("⚙️ 설정")

    # API 키 설정
    st.markdown("### API 키 설정")

    openai_key = st.text_input("OpenAI API Key", type="password")
    anthropic_key = st.text_input("Anthropic API Key", type="password")

    if st.button("저장"):
        st.success("설정이 저장되었습니다!")

    st.markdown("---")

    # 기타 설정
    st.markdown("### 일반 설정")

    theme = st.selectbox("테마", ["라이트", "다크", "자동"])
    language = st.selectbox("언어", ["한국어", "English", "日本語", "中文"])

    st.markdown("---")
    st.markdown("### 정보")
    st.markdown(f"**버전:** 1.0.0")
    st.markdown(f"**빌드 날짜:** {datetime.now().strftime('%Y-%m-%d')}")

# 푸터
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center'>
        <p>AI 업무자동화 플랫폼 © 2025 |
        <a href='#'>문서</a> |
        <a href='#'>지원</a> |
        <a href='#'>피드백</a>
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
