import os


_ALLOWED_BASE = "/var/www/content"


def read_file(filename: str) -> str:
    safe_path = os.path.realpath(os.path.join(_ALLOWED_BASE, filename))
    if not safe_path.startswith(_ALLOWED_BASE + os.sep):
        raise ValueError("Access denied: path outside allowed directory")
    with open(safe_path, "r", encoding="utf-8") as f:
        return f.read()
