"""
AI 업무자동화 플랫폼 - FastAPI 백엔드
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from datetime import datetime

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FastAPI 앱 초기화
app = FastAPI(
    title="AI 업무자동화 플랫폼",
    description="생성형 AI를 활용한 엔터프라이즈급 업무자동화 솔루션",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인으로 제한
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "AI 업무자동화 플랫폼 API",
        "version": "1.0.0",
        "status": "running",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
async def health_check():
    """헬스 체크 엔드포인트"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/api/v1/info")
async def get_info():
    """API 정보 반환"""
    return {
        "platform": "AI 업무자동화 플랫폼",
        "api_version": "v1",
        "features": [
            "문서 자동화",
            "이메일 자동화",
            "데이터 분석",
            "워크플로우 빌더",
            "AI 챗봇",
            "지식 관리 (RAG)"
        ],
        "available_models": [
            "GPT-4",
            "GPT-3.5-turbo",
            "Claude-3-Opus",
            "Claude-3-Sonnet"
        ]
    }


# API 라우터 등록 (추후 구현)
# from src.backend.api.v1 import documents, emails, workflows, analytics, auth
# app.include_router(documents.router, prefix="/api/v1/documents", tags=["documents"])
# app.include_router(emails.router, prefix="/api/v1/emails", tags=["emails"])
# app.include_router(workflows.router, prefix="/api/v1/workflows", tags=["workflows"])
# app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])
# app.include_router(auth.router, prefix="/api/v1/auth", tags=["authentication"])


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """HTTP 예외 핸들러"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """일반 예외 핸들러"""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": str(exc),
            "timestamp": datetime.utcnow().isoformat()
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
