import os
import time
from typing import List, Dict, Any


def list_directory_files(directory_path: str) -> List[Dict[str, Any]]:
    """
    List all files directly within a directory, returning metadata for each.

    Args:
        directory_path: Path to the directory to inspect.

    Returns:
        A list of dicts, each containing:
          - name (str): filename
          - path (str): full path
          - size (int): size in bytes
          - modified (float): modification time as a Unix timestamp
          - modified_readable (str): modification time in ISO-like format

    Raises:
        NotADirectoryError: If the path does not point to a directory.
    """
    if not os.path.isdir(directory_path):
        raise NotADirectoryError(f"Not a directory: {directory_path}")

    results: List[Dict[str, Any]] = []

    for name in os.listdir(directory_path):
        full_path = os.path.join(directory_path, name)
        if not os.path.isfile(full_path):
            continue
        stat = os.stat(full_path)
        results.append(
            {
                "name": name,
                "path": full_path,
                "size": stat.st_size,
                "modified": stat.st_mtime,
                "modified_readable": time.strftime(
                    "%Y-%m-%d %H:%M:%S", time.localtime(stat.st_mtime)
                ),
            }
        )

    return results
