import os
import fnmatch
from typing import List


def search_files(directory: str, pattern: str) -> List[str]:
    """
    Recursively find files in a directory tree that match a filename pattern.

    Args:
        directory: Root directory to search (user-supplied).
        pattern: Glob-style filename pattern (e.g. '*.log', 'report_*.csv').

    Returns:
        A sorted list of absolute file paths matching the pattern.
    """
    matches: List[str] = []

    for root, _dirs, files in os.walk(directory):
        for filename in fnmatch.filter(files, pattern):
            matches.append(os.path.join(root, filename))

    return sorted(matches)
