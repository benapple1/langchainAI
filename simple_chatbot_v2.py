import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

agent = create_agent(
    model=model,
    tools=[],
    system_prompt="You are a helpful chat agent. Be clear, concise and polite, understand the user's intent and respond directly. Stay professional and safe.",
)

chat_history = []

print("Chat Assistant Ready! Type 'bye' or 'exit' to stop.\n")

while True:
    user_input = input("You: ".strip())
    print("\n")
    if user_input.lower() in ["bye", "exit"]:
        print("Assistant: Goodbye")
        break

    messages = chat_history + [{"role": "user", "content": user_input}]

    try:
        result = agent.invoke({"messages": messages})
        reply = result["messages"][-1].content
    except Exception as e:
        reply = f"Sorry, something went wrong: {e}"

    print(f"Assistant: {reply}\n")
    print("-" * 60)

    # update chat history
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})
