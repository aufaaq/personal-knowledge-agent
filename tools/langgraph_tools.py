from langchain_core.tools import tool
from tools.search import search_web as _search_web
from tools.files import read_file as _read_file, list_directory as _list_directory


@tool
def search_web(query: str) -> str:
    """Search the web for current information on any topic."""
    return _search_web(query)


@tool
def read_file(path: str) -> str:
    """Read the contents of a local file. Use this whenever the user asks about a file
    on their machine. Accepts relative paths (e.g. 'main.py') or absolute paths."""
    return _read_file(path)


@tool
def list_directory(path: str) -> str:
    """List all files and folders in a directory. Use '.' to list the current directory.
    Use this to explore the local filesystem before reading a specific file."""
    return _list_directory(path)


TOOLS = [search_web, read_file, list_directory]
