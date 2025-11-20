#!/bin/bash

# AI 업무자동화 플랫폼 설정 스크립트

set -e

echo "🤖 AI 업무자동화 플랫폼 설정을 시작합니다..."

# 색상 코드
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 1. Python 버전 확인
echo -e "${YELLOW}1. Python 버전 확인 중...${NC}"
python_version=$(python3 --version 2>&1 | awk '{print $2}')
required_version="3.11"

if [[ $(echo -e "$python_version\n$required_version" | sort -V | head -n1) == "$required_version" ]]; then
    echo -e "${GREEN}✓ Python $python_version 설치됨${NC}"
else
    echo -e "${RED}✗ Python 3.11 이상이 필요합니다 (현재: $python_version)${NC}"
    exit 1
fi

# 2. 가상환경 생성
echo -e "${YELLOW}2. Python 가상환경 생성 중...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓ 가상환경 생성 완료${NC}"
else
    echo -e "${GREEN}✓ 가상환경이 이미 존재합니다${NC}"
fi

# 3. 가상환경 활성화
echo -e "${YELLOW}3. 가상환경 활성화...${NC}"
source venv/bin/activate
echo -e "${GREEN}✓ 가상환경 활성화 완료${NC}"

# 4. pip 업그레이드
echo -e "${YELLOW}4. pip 업그레이드 중...${NC}"
pip install --upgrade pip > /dev/null 2>&1
echo -e "${GREEN}✓ pip 업그레이드 완료${NC}"

# 5. 의존성 설치
echo -e "${YELLOW}5. 의존성 설치 중 (시간이 걸릴 수 있습니다)...${NC}"
pip install -r requirements.txt > /dev/null 2>&1
echo -e "${GREEN}✓ 의존성 설치 완료${NC}"

# 6. 환경 변수 파일 확인
echo -e "${YELLOW}6. 환경 변수 파일 확인...${NC}"
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ .env 파일 생성됨${NC}"
    echo -e "${YELLOW}⚠️  .env 파일을 편집하여 API 키를 설정하세요${NC}"
else
    echo -e "${GREEN}✓ .env 파일이 이미 존재합니다${NC}"
fi

# 7. 디렉토리 생성
echo -e "${YELLOW}7. 필요한 디렉토리 생성...${NC}"
mkdir -p logs data/uploads data/exports
echo -e "${GREEN}✓ 디렉토리 생성 완료${NC}"

# 8. Docker 확인 (선택사항)
echo -e "${YELLOW}8. Docker 설치 확인...${NC}"
if command -v docker &> /dev/null; then
    echo -e "${GREEN}✓ Docker 설치됨 ($(docker --version))${NC}"

    if command -v docker-compose &> /dev/null; then
        echo -e "${GREEN}✓ Docker Compose 설치됨 ($(docker-compose --version))${NC}"
    else
        echo -e "${YELLOW}⚠️  Docker Compose가 설치되어 있지 않습니다${NC}"
    fi
else
    echo -e "${YELLOW}⚠️  Docker가 설치되어 있지 않습니다 (선택사항)${NC}"
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✓ 설정이 완료되었습니다!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "다음 단계:"
echo ""
echo "1. .env 파일에 API 키 설정:"
echo "   nano .env"
echo ""
echo "2. 백엔드 서버 실행:"
echo "   uvicorn src.backend.main:app --reload"
echo ""
echo "3. 프론트엔드 실행 (새 터미널):"
echo "   streamlit run src/frontend/app.py"
echo ""
echo "또는 Docker로 전체 스택 실행:"
echo "   docker-compose up -d"
echo ""
echo "문서: docs/AI_AUTOMATION_BLUEPRINT.md"
echo ""
