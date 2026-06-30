import os
from typing import Optional


def check_file_exists(file_path: str) -> Optional[int]:
    """
    Check whether a file exists and return its size in bytes.

    Args:
        file_path: The path to inspect.

    Returns:
        The file size in bytes if a file exists at the path, or None otherwise.
    """
    if os.path.isfile(file_path):
        return os.path.getsize(file_path)
    return None
