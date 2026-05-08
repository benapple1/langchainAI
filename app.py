import os

import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

agent = create_agent(
    model=model,
    tools=[],
    system_prompt=(
        "You are a helpful chat assistant. Keep answers conversational, clear, "
        "and concise. Avoid markdown formatting unless the user asks for it."
    ),
)


st.title("LangChain Gemini Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    try:
        result = agent.invoke({"messages": st.session_state.messages})
        reply = result["messages"][-1].content
    except Exception as e:
        reply = f"Sorry, something went wrong: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.write(reply)
