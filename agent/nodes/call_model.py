import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage
from tools.langgraph_tools import TOOLS
from agent.state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model=os.environ.get("LLM_MODEL", "gemini-2.5-flash"),
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0
)
llm_with_tools = llm.bind_tools(TOOLS)

SYSTEM_PROMPT = """You are a personal research assistant with web search and file tools.
Use tools when you need current information or to read local files."""


async def call_model(state: AgentState) -> dict:
    messages = state["messages"]

    if not any(isinstance(m, SystemMessage) for m in messages):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = await llm_with_tools.ainvoke(messages)
    return {
        "messages": [response],
        "iteration_count": state.get("iteration_count", 0) + 1
    }
