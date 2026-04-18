from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from agent.state import AgentState
from agent.nodes.call_model import call_model
from agent.nodes.run_tools import run_tools


def should_continue(state: AgentState) -> str:
    if state.get("iteration_count", 0) >= 10:
        return END
    last = state["messages"][-1]
    if hasattr(last, "tool_calls") and last.tool_calls:
        return "run_tools"
    return END


def build_graph(checkpointer):
    graph = StateGraph(AgentState)

    graph.add_node("call_model", call_model)
    graph.add_node("run_tools", run_tools)

    graph.add_edge(START, "call_model")
    graph.add_conditional_edges("call_model", should_continue)
    graph.add_edge("run_tools", "call_model")

    return graph.compile(
        checkpointer=checkpointer,
        interrupt_before=["run_tools"]
    )
