import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from tools.registry import TOOL_REGISTRY
from tools.schemas import TOOL_DECLARATIONS

load_dotenv()
LLM_MODEL = os.environ.get("LLM_MODEL", "gemini-2.5-flash-lite")
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

SYSTEM_PROMPT = """You are a personal research assistant.
You have access to web search and file tools.
Use them when you need current information or to read local files.
Always cite your sources."""

GENERATE_CONFIG = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=[TOOL_DECLARATIONS]
)


def run_agent(user_input: str, contents: list = None) -> tuple[str, list]:
    if contents is None:
        contents = []

    contents.append({
        "role": "user",
        "parts": [{"text": user_input}]
    })

    max_iterations = 5
    iteration = 0

    while iteration < max_iterations:
        iteration += 1
        print(f"  [iteration {iteration}, history length: {len(contents)}]")

        response = client.models.generate_content(
            model = LLM_MODEL,
            contents=contents,
            config=GENERATE_CONFIG
        )
        candidate = response.candidates[0]
        if candidate.content is None:
            return "No response from model.", contents
        response_parts = list(candidate.content.parts)

        contents.append(candidate.content)

        tool_call_parts = [
            p for p in response_parts
            if hasattr(p, "function_call") and p.function_call is not None and p.function_call.name
        ]

        if tool_call_parts:
            result_parts = []
            for part in tool_call_parts:
                name = part.function_call.name
                args = dict(part.function_call.args)
                print(f"  → calling tool: {name}({args})")

                try:
                    result = TOOL_REGISTRY[name](**args)
                except Exception as e:
                    result = f"Error: {str(e)}"

                result_parts.append(
                    types.Part(
                        function_response=types.FunctionResponse(
                            name=name,
                            response={"result": str(result)}
                        )
                    )
                )

            contents.append(types.Content(role="user", parts=result_parts))
            continue

        text_parts = [p.text for p in response_parts if hasattr(p, "text") and p.text]
        return "\n".join(text_parts), contents

    return "Max iterations reached.", contents


if __name__ == "__main__":
    contents = []
    print("Agent ready. Ctrl+C to exit.\n")
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            response, contents = run_agent(user_input, contents)
            print(f"\nAgent: {response}\n")
        except KeyboardInterrupt:
            print("\nBye.")
            break
