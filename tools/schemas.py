from google.genai import types

TOOL_DECLARATIONS = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="search_web",
            description="Search the web for current information on any topic",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "query": types.Schema(
                        type=types.Type.STRING,
                        description="The search query"
                    )
                },
                required=["query"]
            )
        ),
        types.FunctionDeclaration(
            name="read_file",
            description="Read the contents of a local file",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "path": types.Schema(
                        type=types.Type.STRING,
                        description="Absolute or relative file path"
                    )
                },
                required=["path"]
            )
        ),
        types.FunctionDeclaration(
            name="list_directory",
            description="List files in a directory",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "path": types.Schema(
                        type=types.Type.STRING,
                        description="Directory path to list"
                    )
                },
                required=["path"]
            )
        ),
    ]
)
