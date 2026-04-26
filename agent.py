from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from tools import tools

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
agent = create_react_agent(llm, tools)

def run_agent(task: str):
    result = agent.invoke({"messages": [("user", task)]})
    messages = []
    for msg in result["messages"]:
        if hasattr(msg, "content") and msg.content:
            role = type(msg).__name__.replace("Message", "")
            messages.append(f"[{role}]: {msg.content}")
    return "\n\n".join(messages)
