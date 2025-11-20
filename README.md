# 🤖 AI 업무자동화 플랫폼

생성형 AI를 활용한 엔터프라이즈급 업무자동화 솔루션

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)

## 📋 목차

- [소개](#소개)
- [주요 기능](#주요-기능)
- [기술 스택](#기술-스택)
- [시작하기](#시작하기)
- [프로젝트 구조](#프로젝트-구조)
- [문서](#문서)
- [기여](#기여)
- [라이선스](#라이선스)

## 🎯 소개

AI 업무자동화 플랫폼은 생성형 AI(GPT-4, Claude 등)를 활용하여 반복적인 업무를 자동화하고 생산성을 80% 이상 향상시키는 엔터프라이즈급 솔루션입니다.

### 핵심 가치

- **시간 절약**: 반복 업무 자동화로 시간 절감
- **정확성 향상**: AI 기반 품질 검증으로 오류 최소화
- **확장성**: 다양한 부서와 업무에 적용 가능
- **사용자 친화적**: 코딩 지식 없이도 사용 가능

## 🚀 주요 기능

### 📄 문서 자동화
- 문서 요약 (다양한 길이 옵션)
- 다국어 번역 (30개 이상 언어)
- 템플릿 기반 문서 생성
- 자동 문서 분류 및 태깅

### ✉️ 이메일 자동화
- AI 기반 자동 응답
- 이메일 드래프트 생성
- 감정 분석 및 우선순위 분류
- 일정 관리 및 리마인더

### 📊 데이터 분석 및 리포팅
- 자동 데이터 시각화
- AI 기반 인사이트 추출
- 정기 보고서 자동 생성
- 이상 탐지 및 예측

### 🔄 워크플로우 자동화
- 드래그 앤 드롭 워크플로우 빌더
- 템플릿 라이브러리
- 스케줄링 (Cron/Interval)
- 외부 서비스 통합 (Gmail, Slack, Salesforce 등)

### 💬 AI 챗봇
- 24/7 고객 대응
- FAQ 자동 응답
- 대화 맥락 유지
- 감정 인식

### 📚 지식 관리 (RAG)
- 벡터 기반 시맨틱 검색
- 사내 문서 Q&A 시스템
- 자동 학습 및 개선

## 💻 기술 스택

### 프론트엔드
- **Streamlit** - 웹 UI
- **Plotly/Altair** - 데이터 시각화

### 백엔드
- **FastAPI** - REST API
- **Celery + Redis** - 비동기 작업 큐
- **PostgreSQL** - 데이터베이스

### AI/ML
- **LangChain** - LLM 오케스트레이션
- **OpenAI GPT-4** - 언어 모델
- **Anthropic Claude** - 언어 모델
- **Pinecone/Chroma** - 벡터 데이터베이스

### DevOps
- **Docker** - 컨테이너화
- **Kubernetes** - 오케스트레이션
- **Prometheus + Grafana** - 모니터링

## 🏁 시작하기

### 사전 요구사항

- Python 3.11 이상
- Docker & Docker Compose (선택사항)
- OpenAI 또는 Anthropic API 키

### 빠른 시작 (Docker)

1. **저장소 클론**
```bash
git clone https://github.com/yourusername/ai-automation-platform.git
cd ai-automation-platform
```

2. **환경 변수 설정**
```bash
cp .env.example .env
# .env 파일을 편집하여 API 키 입력
```

3. **Docker로 실행**
```bash
docker-compose up -d
```

4. **브라우저에서 접속**
- 프론트엔드: http://localhost:8501
- API 문서: http://localhost:8000/docs
- Flower (Celery 모니터링): http://localhost:5555

### 로컬 개발 환경

1. **가상환경 생성 및 활성화**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **의존성 설치**
```bash
pip install -r requirements.txt
```

3. **데이터베이스 설정**
```bash
# PostgreSQL 실행 (Docker)
docker run -d \
  --name postgres \
  -e POSTGRES_USER=aiuser \
  -e POSTGRES_PASSWORD=aipassword \
  -e POSTGRES_DB=ai_automation \
  -p 5432:5432 \
  postgres:15-alpine

# Redis 실행 (Docker)
docker run -d \
  --name redis \
  -p 6379:6379 \
  redis:7-alpine
```

4. **서비스 실행**
```bash
# Terminal 1: 백엔드 API
uvicorn src.backend.main:app --reload --port 8000

# Terminal 2: 프론트엔드
streamlit run src/frontend/app.py

# Terminal 3: Celery 워커
celery -A src.workflow_engine.tasks worker --loglevel=info
```

## 📁 프로젝트 구조

```
ai-automation-platform/
├── docs/                   # 문서
│   └── AI_AUTOMATION_BLUEPRINT.md  # 상세 청사진
├── src/                    # 소스 코드
│   ├── frontend/          # Streamlit UI
│   ├── backend/           # FastAPI 백엔드
│   ├── ai_engine/         # AI 서비스
│   ├── workflow_engine/   # 워크플로우 엔진
│   ├── integrations/      # 외부 통합
│   └── utils/             # 유틸리티
├── data/                   # 데이터 파일
├── scripts/                # 유틸리티 스크립트
├── configs/                # 설정 파일
├── deploy/                 # 배포 관련
├── docker-compose.yml      # Docker 구성
├── Dockerfile              # Docker 이미지
├── requirements.txt        # Python 의존성
└── .env.example            # 환경 변수 템플릿
```

## 📚 문서

상세한 문서는 다음 링크에서 확인하세요:

- [📘 전체 청사진](docs/AI_AUTOMATION_BLUEPRINT.md) - 아키텍처, 기능, 로드맵
- [🔧 API 문서](http://localhost:8000/docs) - Swagger UI
- [📖 사용자 가이드](#) - 곧 출시
- [🛠️ 개발자 가이드](#) - 곧 출시

## 🤝 기여

기여를 환영합니다! 다음 단계를 따라주세요:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 📞 지원

- 이슈 리포트: [GitHub Issues](https://github.com/yourusername/ai-automation-platform/issues)
- 이메일: support@ai-automation.com
- 문서: https://docs.ai-automation.com

## 🙏 감사의 말

이 프로젝트는 다음 오픈소스 프로젝트들의 도움을 받았습니다:
- [Streamlit](https://streamlit.io/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [LangChain](https://www.langchain.com/)
- [OpenAI](https://openai.com/)
- [Anthropic](https://www.anthropic.com/)

---

**Made with ❤️ by AI Automation Team**
