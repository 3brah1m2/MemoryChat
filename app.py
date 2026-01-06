import streamlit as st
from chatbot import chatbot

st.set_page_config(page_title="MemoryChat")
st.title("MemoryChat")
if 'messages' not in st.session_state:
    st.session_state.messages = []

prompt = st.chat_input('Type something: ')

if prompt and prompt.strip():
    st.session_state.messages.append(
        {'role':'user', 'content':prompt}
    )

    reply = chatbot(prompt)

    if reply:
        st.session_state.messages.append(
            {'role':'ai', 'content':reply}
        )

for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.write(msg['content'])