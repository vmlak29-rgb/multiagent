import streamlit as st
from supervisor import supervisor
from memory import add_message
st.set_page_config(page_title="Multi-Agent AI Chatbot")
st.title(" Multi-Agent AI Chatbot")
if "chat" not in st.session_state:
    st.session_state.chat = []
user_input = st.text_input("You:")
if user_input:
    add_message("user", user_input)
    responses = supervisor(user_input)
    final_response = "\n\n---\n\n".join(responses)
    add_message("bot", final_response)
    st.session_state.chat.append(("You", user_input))
    st.session_state.chat.append(("Bot", final_response))
for role, msg in st.session_state.chat:
    if role == "You":
        st.write("🧑", msg)
    else:
        st.write("🤖", msg)