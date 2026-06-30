import os
import fnmatch
from typing import List


def search_files(directory: str, pattern: str) -> List[str]:
    matches = []
    for root, _dirs, files in os.walk(directory):
        for filename in fnmatch.filter(files, pattern):
            matches.append(os.path.join(root, filename))
    return matches
