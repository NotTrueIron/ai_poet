from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
import os
import streamlit as st

# load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

st.title("_AI 시인_ :sunglasses:")

title = st.text_input("시의 주제를 입력하세요", "겨울")
st.write("시의 주제 : ", title)

if st.button("시 작성"):
  with st.spinner("Wait for it...", show_time = True):
    llm = init_chat_model(
    # "claude-sonnet-4-5-20250929",
    # # Kwargs passed to the model:
    # temperature=0.7,
    # timeout=30,
    # max_tokens=1000,
    "gpt-4o-mini",
    api_key = api_key
    )

    # result = llm.invoke('Hello')

    # 프롬프트 템플릿 생성
    prompt = ChatPromptTemplate.from_messages([
      ("system", "너는 매우 도움이 되는 조력자야."),
      ("user", "{input}")
    ])

    # chain = prompt | llm
    # result = chain.invoke({"input" : "안녕하세요."})

    # 문자열 출력 파서
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser
    result = chain.invoke({"input" : title + "에 대한 시를 지어 줘."})
    st.write(result)