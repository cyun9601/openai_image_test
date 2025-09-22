# OpenAI 이미지 생성 API 테스트 도구

Streamlit을 사용한 OpenAI DALL-E API 테스트 웹 애플리케이션입니다.

## 기능

- 🎨 **GPT-Image-1, DALL-E 2, DALL-E 3 지원**: 세 모델 모두 테스트 가능
- ⚙️ **다양한 파라미터 조정**: 모델, 프롬프트, 크기, 품질, 스타일 등
- 🖼️ **실시간 이미지 미리보기**: 생성된 이미지를 즉시 확인
- 📊 **API 응답 분석**: `to_dict()` 메서드를 통한 상세한 응답 정보
- 💾 **이미지 다운로드**: Base64 형식으로 생성된 이미지 다운로드

## 설치 및 실행

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. API 키 설정
다음 중 하나의 방법으로 OpenAI API 키를 설정하세요:

#### 방법 1: .env 파일 사용 (권장)
```bash
# 1. .env 파일 생성
cp env.example .env

# 2. .env 파일 편집하여 실제 API 키 입력
# OPENAI_API_KEY=sk-proj-your-actual-api-key-here
```

#### 방법 2: 환경 변수 설정
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="your-api-key-here"

# Windows (CMD)
set OPENAI_API_KEY=your-api-key-here

# macOS/Linux
export OPENAI_API_KEY="your-api-key-here"
```

### 3. 애플리케이션 실행
```bash
streamlit run app.py
```

## 사용법

1. **모델 선택**: GPT-Image-1, DALL-E 2 또는 DALL-E 3 선택
2. **프롬프트 입력**: 생성하고 싶은 이미지를 자세히 설명
3. **파라미터 조정**: 크기, 품질, 스타일 등 설정
4. **이미지 생성**: "이미지 생성" 버튼 클릭
5. **결과 확인**: 생성된 이미지와 API 응답 정보 확인

## 지원하는 파라미터

### DALL-E 2
- 모델: `dall-e-2`
- 이미지 개수: 1-10개
- 크기: auto, 256x256, 512x512, 1024x1024
- 품질: auto, standard
- 응답 형식: URL 또는 Base64

### DALL-E 3
- 모델: `dall-e-3`
- 이미지 개수: 1개 (고정)
- 크기: auto, 1024x1024, 1024x1792, 1792x1024
- 품질: auto, standard, hd
- 스타일: vivid, natural
- 응답 형식: URL 또는 Base64

### GPT-Image-1
- 모델: `gpt-image-1`
- 이미지 개수: 1-10개
- 크기: auto, 1024x1024, 1536x1024, 1024x1536
- 품질: auto, high, medium, low
- 배경 투명도: auto, transparent, opaque
- 안전성 수준: auto, low
- 이미지 포맷: png, jpeg, webp
- 압축 설정: 0-100 (webp, jpeg만)

## 파일 구조

```
├── app.py              # Streamlit 메인 애플리케이션
├── api_test.py         # OpenAI API 테스트 스크립트
├── requirements.txt    # Python 의존성
├── env.example         # 환경 변수 예시 파일
├── README.md           # 프로젝트 설명서
├── output.png          # 생성된 이미지 파일
├── utils/              # 유틸리티 모듈
│   └── util.py         # 이미지 데이터 처리 유틸리티
└── venv/               # Python 가상환경 (로컬 개발용)
```

## 주의사항
- OpenAI API 키가 필요합니다
- API 사용량에 따라 비용이 발생할 수 있습니다
- DALL-E 3는 한 번에 1개의 이미지만 생성 가능합니다
- GPT-Image-1은 스타일 설정을 지원하지 않습니다
- GPT-Image-1의 투명 배경은 PNG 또는 WebP 포맷에서만 지원됩니다
- 압축 설정은 JPEG와 WebP 포맷에서만 사용 가능합니다