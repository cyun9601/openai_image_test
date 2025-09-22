import streamlit as st
import base64
from openai import OpenAI
import os
from utils.util import omit_image_data_from_response_dict

# .env 파일 로드 (python-dotenv 패키지 사용)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  

# 페이지 설정
st.set_page_config(
    page_title="OpenAI 이미지 생성 테스트",
    page_icon="🎨",
    layout="wide"
)

# API 키 설정 - 환경 변수에서 가져오기
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("❌ OPENAI_API_KEY 환경 변수가 설정되지 않았습니다.")
    st.info("다음 중 하나의 방법으로 API 키를 설정하세요:")
    st.code("""
# 방법 1: 환경 변수로 설정
export OPENAI_API_KEY="your-api-key-here"

# 방법 2: .env 파일 생성
cp env.example .env
# 그 후 .env 파일을 편집하여 실제 API 키 입력
    """)
    st.stop()

# 제목
st.title("🎨 OpenAI 이미지 생성 API 테스트")

# 사이드바에 파라미터 설정
st.sidebar.header("📝 이미지 생성 설정")

# 모델 선택
model = st.sidebar.selectbox(
    "모델 선택",
    ["gpt-image-1", "dall-e-3", "dall-e-2"],
    index= 1 # 0
)

# 프롬프트 입력
prompt = st.sidebar.text_area(
    "이미지 설명 (프롬프트)",
    value="A cute baby sea otter",
    height=100,
    help="생성하고 싶은 이미지를 자세히 설명해주세요."
)

# 이미지 개수 (DALL-E 3는 1개만 지원)
if model == "dall-e-3":
    n = 1
    st.sidebar.info("DALL-E 3는 한 번에 1개의 이미지만 생성할 수 있습니다.")
else:
    n = st.sidebar.slider("생성할 이미지 개수", 1, 10, 1)

# 이미지 투명도 설정 (gpt-image-1 만 지원)
if model == "gpt-image-1": 
    background_options = ["auto", "transparent", "opaque"]
    background = st.sidebar.selectbox("이미지 배경 투명도", background_options, index=0)

# 이미지 안전성 수준 제어 (gpt-image-1 만 지원)
if model == "gpt-image-1":
    moderation_options = ["auto", "low"]
    moderation = st.sidebar.selectbox("이미지 안전성 수준 제어", moderation_options, index=0)

# 생성 이미지 포맷 (gpt-image-1 만 지원)
if 'background' in locals() and background == "transparent":
    output_format_options = ["png", "webp"]
    output_format = st.sidebar.selectbox(
        "생성 이미지 포맷",
        output_format_options,
        index=0,
        help="생성 이미지 포맷. png, webp 중 선택 가능합니다."
    )
else: 
    output_format = st.sidebar.selectbox(
        "생성 이미지 포맷",
        ["png", "jpeg", "webp"],
        index=0,
        help="생성 이미지 포맷. png, jpeg, webp 중 선택 가능합니다."
    )

# 이미지 압축 옵션 (gpt-image-1 만 지원)
if model == "gpt-image-1" and output_format in ["webp", "jpeg"]:
    default_compression = 100
    output_compression = st.sidebar.slider("이미지 압축 정도", 0, 100, default_compression, help="0: 높은 압축, 100: 낮은 압축")

# partial images (TODO)

# 품질 설정
if model == "gpt-image-1":
    quality = st.sidebar.selectbox(
        "이미지 품질",
        ["auto", "high", "medium", "low"],
        index= 3, # 0,
        help="auto, high, medium, low 중 선택 가능합니다."
    )
elif model == "dall-e-3":
    quality = st.sidebar.selectbox(
        "이미지 품질",
        ["auto", "standard", "hd"],
        index=0,
        help="auto, standard, hd 중 선택 가능합니다."
    )
elif model == "dall-e-2": 
    quality = st.sidebar.selectbox(
        "이미지 품질",
        ["auto", "standard"],
        index=0,
        help="auto, standard 중 선택 가능합니다."
    )

# 이미지가 반환되는 형식 (dall-e-2, dall-e-3 만 사용 가능)
if model in ["dall-e-2", "dall-e-3"]:
    response_format = st.sidebar.selectbox(
        "이미지가 반환되는 형식",
        ["url", "b64_json"],
        index=0,
        help="url: 이미지 URL 반환(60분간 유효), b64_json: Base64 인코딩된 이미지 데이터 반환"
    )

# 이미지 크기
if model == "gpt-image-1":
    size_options = ["auto", "1024x1024", "1536X1024", "1024X1536"]
    size = st.sidebar.selectbox("이미지 크기", size_options, index=1) # 0)
elif model == "dall-e-3":
    size_options = ["1024x1024", "1024x1792", "1792x1024"]
    size = st.sidebar.selectbox("이미지 크기", size_options, index=0)
elif model == "dall-e-2":
    size_options = ["256x256", "512x512", "1024x1024"]
    size = st.sidebar.selectbox("이미지 크기", size_options, index=0)

# stream (TODO) (gpt-image-1 만 지원)

# 스타일 설정 (dall-e-3만 지원)
if model == "dall-e-3":
    style = st.sidebar.selectbox(
        "이미지 스타일",
        ["vivid", "natural"],
        help="vivid: 더 창의적이고 예술적인 스타일, natural: 더 사실적인 스타일"
    )


# 사용자 정의 설정
st.sidebar.header("⚙️ 고급 설정")
user = st.sidebar.text_input("사용자 ID (선택사항)", placeholder="요청을 추적하기 위한 사용자 식별자")

# 생성 버튼
generate_button = st.sidebar.button("🚀 이미지 생성", type="primary")

# 메인 컨텐츠 영역
col1, col2 = st.columns([1, 1])

with col1:
    st.header("🖼️ 생성된 이미지")
    
    if generate_button:
        try:
            # OpenAI 클라이언트 초기화
            client = OpenAI()
            
            # API 호출 파라미터 구성
            params = {
                "model": model,
                "prompt": prompt,
                "n": n,
                # "quality": quality,
                "size": size,
            }
            
            # gpt-image-1 전용 파라미터 추가
            if model == "gpt-image-1":
                if 'background' in locals(): 
                    params["background"] = background
                if 'moderation' in locals():
                    params["moderation"] = moderation
                if 'output_format' in locals():
                    params["output_format"] = output_format
                if 'output_compression' in locals() and output_format in ["webp", "jpeg"]:
                    params["output_compression"] = output_compression

            # dall-e-3 전용 파라미터 추가
            if model == "dall-e-3":
                if 'style' in locals():
                    params["style"] = style

            # dall-e-2 & dall-e-3 전용 파라미터 추가 
            if model in ["dall-e-2", "dall-e-3"]:
                if 'response_format' in locals():
                    params["response_format"] = response_format

            # 사용자 ID 추가
            if user:
                params["user"] = user
            
            # 로딩 표시
            with st.spinner("이미지를 생성 중입니다..."):
                response = client.images.generate(**params)
            
            # 응답 처리
            st.success("이미지가 성공적으로 생성되었습니다!")
            
            # 이미지 표시
            for i, image_data in enumerate(response.data):
                st.subheader(f"이미지 {i+1}")
                
                if 'response_format' in locals() and response_format == "url":
                    st.image(image_data.url, caption=f"생성된 이미지 {i+1}")
                else:
                    # Base64 데이터를 이미지로 변환
                    image_bytes = base64.b64decode(image_data.b64_json)
                    st.image(image_bytes, caption=f"생성된 이미지 {i+1}")
                    
                    # 이미지 다운로드 버튼
                    st.download_button(
                        label=f"이미지 {i+1} 다운로드",
                        data=image_bytes,
                        file_name=f"generated_image_{i+1}.png",
                        mime="image/png"
                    )
            
            # 세션 상태에 응답 저장
            st.session_state.last_response = response
            
        except Exception as e:
            st.error(f"이미지 생성 중 오류가 발생했습니다: {str(e)}")
            st.session_state.last_response = None

with col2:
    st.header("📊 API 응답 정보")
    
    if 'last_response' in st.session_state and st.session_state.last_response:
        response = st.session_state.last_response
        
        # 응답을 딕셔너리로 변환
        response_dict = response.to_dict()
        
        # JSON 형태로 표시
        st.subheader("전체 응답 데이터")
        st.json(omit_image_data_from_response_dict(response_dict))
        
        # 주요 정보 요약
        st.subheader("응답 요약")
        col_info1, col_info2 = st.columns(2)
        
        with col_info1:
            st.metric("생성된 이미지 수", len(response.data))
            st.metric("생성 시간", response.created)
        
        with col_info2:
            if 'response_format' in locals():
                st.metric("응답 형식", response_format)
            if hasattr(response.data[0], 'url'):
                st.metric("이미지 URL", "✅ 제공됨")
            else:
                st.metric("Base64 데이터", "✅ 제공됨")
        
        # 개별 이미지 정보
        st.subheader("개별 이미지 정보")

        for i, image_data in enumerate(omit_image_data_from_response_dict(response.to_dict())['data']):
            with st.expander(f"이미지 {i+1} 상세 정보"):
                st.json(image_data)
    else:
        st.info("이미지를 생성하면 여기에 API 응답 정보가 표시됩니다.")