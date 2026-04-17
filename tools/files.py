import os


def read_file(path: str) -> str:
    try:
        for encoding in ("utf-8-sig", "utf-16", "latin-1"):
            try:
                with open(path, "r", encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        return "Error: could not decode file with any supported encoding"
    except FileNotFoundError:
        return f"Error: file not found: {path}"
    except PermissionError:
        return f"Error: permission denied: {path}"
    except Exception as e:
        return f"Error reading file: {str(e)}"


def list_directory(path: str) -> str:
    try:
        entries = os.listdir(path)
        if not entries:
            return f"(empty directory: {path})"
        lines = []
        for name in sorted(entries):
            full = os.path.join(path, name)
            prefix = "[dir] " if os.path.isdir(full) else "[file]"
            lines.append(f"{prefix} {name}")
        return "\n".join(lines)
    except FileNotFoundError:
        return f"Error: directory not found: {path}"
    except PermissionError:
        return f"Error: permission denied: {path}"
    except Exception as e:
        return f"Error listing directory: {str(e)}"
