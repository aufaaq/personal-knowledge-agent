from tools.search import search_web
from tools.files import read_file, list_directory

TOOL_REGISTRY = {
    "search_web": search_web,
    "read_file": read_file,
    "list_directory": list_directory,
}
