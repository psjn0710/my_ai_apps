##### 기본 정보 불러오기 ####
# Streamlit 패키지 추가
import streamlit as st
# OpenAI 패키지 추가
import openai

##### 기능 구현 함수 #####
def askGpt(prompt, apikey):
    # OpenAI API 클라이언트를 초기화합니다.
    client = openai.OpenAI(api_key=apikey)
    # GPT 모델에 프롬프트를 보내어 응답을 요청합니다.
    response = client.responses.create(
        model="gpt-5.6-luna",   # 요약 작업은 최저가 모델로 충분
        input=prompt
    )
    # 응답에서 요약된 텍스트를 추출하여 반환합니다.
    return response.output_text

##### 메인 함수 #####
def main():
    st.set_page_config(page_title="동화 생성 프로그램")

    # 사이드바 - API 키 입력
    with st.sidebar:
        openai_apikey = st.text_input(
            label='OPENAI API 키',
            placeholder='Enter Your API Key',
            value='',
            type='password'
        )

    st.header("📃동화 생성프로그램")
    st.markdown('---')
    
    text = st.text_area("생성할 이야기의 주제와 등장인물, 이야기의 분위기, 길이(100줄 이내) 등을 입력하세요")
    if st.button("생성"):
        prompt = f'''
        # 역할
        너는 국내 최고의 이야기꾼이야, 아이들에게 이야기를 생성해줘
        
        # 규칙
        - 입력된 사항을 기반으로, 분위기와, 등장인물, 길이에 맞춰 이야기를 생성
        - 구체적인 입력사항이 부족하거나 없을경우, 부족한 입력사항에 대해 다시 작성하도록 출력
        - 요구된 길이에맞춰 100줄이내로 작성
        - 각 줄은 1문장 이내
        
        # 입력 글
        {text}
        '''
        if openai_apikey:
            try:
                st.info(askGpt(prompt, openai_apikey))
            except Exception as e:
                st.error(f"요약 작업 중 에러가 발생했습니다: {str(e)}")
        else:
            st.info("API 키를 입력하세요")

if __name__=="__main__":
    main()