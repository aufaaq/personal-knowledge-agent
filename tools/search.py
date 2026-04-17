import os
from tavily import TavilyClient


def search_web(query: str) -> str:
    """Search the web and return a formatted string of results."""
    client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    response = client.search(query=query, max_results=5)

    results = []
    for r in response.get("results", []):
        title = r.get("title", "No title")
        url = r.get("url", "")
        content = r.get("content", "").strip()
        results.append(f"**{title}**\n{url}\n{content}")

    return "\n\n---\n\n".join(results) if results else "No results found."
