import streamlit as st
from langchain_ollama import ChatOllama
llm=ChatOllama(model="llama3.2:3b", temperature=0.3, num_predict=80, num_ctx=2048, keep_alive="30m")
st.set_page_config(page_title="Basic Chatbot")
st.title("Basic Chatbot")
st.caption("Built using Llama3.2")
if "messages" not in st.session_state:
    st.session_state.messages=[]
ip=st.chat_input("Ask me")
with st.container(border=True):
    for i in st.session_state.messages:
        st.write(i["role"], ":", i["content"])
        
    if ip:
        st.session_state.messages.append({"role": "You", "content": ip})
        st.write("You: ", ip)
        with st.spinner("thinking"):
            r=llm.invoke([
                ("system", "you are helpful chatbot, give clear answers in 3 to 5 lines."), ("human", ip)
            ])
        st.write("Chat: ", r.content)
        st.session_state.messages.append({"role": "Chat", "content": r.content})