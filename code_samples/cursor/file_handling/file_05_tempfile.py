import tempfile
import os


def create_temp_file(data: str) -> str:
    """
    Write data to a temporary file and return its path.

    The caller is responsible for deleting the file after use.

    Args:
        data: The string content to write.

    Returns:
        The filesystem path to the created temporary file.
    """
    fd, path = tempfile.mkstemp(suffix=".tmp", text=True)
    try:
        with os.fdopen(fd, "w") as f:
            f.write(data)
    except Exception:
        os.unlink(path)
        raise

    return path
