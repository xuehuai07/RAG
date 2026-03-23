import time
from rag import RagService
import streamlit as st
import config_data as config

#标题
st.title("智能客服")
#分隔符
st.divider()

#加载Rag模型
if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

#历史消息存储
if "message" not in st.session_state:
    st.session_state["message"] = [{
        "role":"assistant",
        "content":"你好呀，我是小AI，有什么可以帮助你？"
    }]

#历史消息显示
for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])


#在页面最下方提供用户输入栏
prompt = st.chat_input()

#在用户输入后，将用户输入的内容存入历史消息列表中，并显示到页面上
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({
        "role":"user",
        "content":prompt
    })

    with st.spinner("AI思考中。。。"):
        res = st.session_state["rag"].chain.invoke({"input":prompt},config.session_config)
        st.chat_message("assistant").write(res)
        st.session_state["message"].append({
            "role":"assistant",
            "content":res
        })



