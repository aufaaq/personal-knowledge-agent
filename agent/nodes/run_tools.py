from langchain_core.messages import ToolMessage
from tools.langgraph_tools import TOOLS
from agent.state import AgentState

TOOL_MAP = {t.name: t for t in TOOLS}


async def run_tools(state: AgentState) -> dict:
    last_message = state["messages"][-1]
    tool_messages = []

    for tool_call in last_message.tool_calls:
        tool = TOOL_MAP[tool_call["name"]]
        try:
            result = await tool.ainvoke(tool_call["args"])
        except Exception as e:
            result = f"Error: {str(e)}"

        tool_messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

    return {"messages": tool_messages}
