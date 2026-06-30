import tempfile
import os


def write_temp_file(data: str) -> str:
    fd, path = tempfile.mkstemp(prefix="app_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(data)
    except Exception:
        os.unlink(path)
        raise
    return path
