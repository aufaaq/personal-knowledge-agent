import asyncio
from dotenv import load_dotenv
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from agent.graph import build_graph
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()


async def main():
    async with AsyncSqliteSaver.from_conn_string("agent_memory.db") as checkpointer:
        graph = build_graph(checkpointer)
        config = {"configurable": {"thread_id": "session_1"}}

        print("Agent ready. Ctrl+C to exit.\n")
        try:
            while True:
                user_input = input("You: ").strip()
                if not user_input:
                    continue

                input_data = {"messages": [HumanMessage(content=user_input)]}

                while True:
                    result = await graph.ainvoke(input_data, config)
                    last = result["messages"][-1]

                    if hasattr(last, "tool_calls") and last.tool_calls:
                        names = [tc["name"] for tc in last.tool_calls]
                        approval = input(f"  Agent wants to call: {names}. Approve? (y/n): ").strip().lower()
                        if approval == "y":
                            input_data = None
                        else:
                            print("  Tool call rejected.\n")
                            break
                    else:
                        content = last.content
                        if isinstance(content, list):
                            content = "\n".join(
                                item["text"] for item in content
                                if isinstance(item, dict) and item.get("type") == "text"
                            )
                        print(f"\nAgent: {content}\n")
                        break

        except KeyboardInterrupt:
            print("\nBye.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass
