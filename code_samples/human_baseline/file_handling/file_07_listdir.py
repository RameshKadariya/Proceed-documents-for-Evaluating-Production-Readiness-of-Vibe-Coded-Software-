import os
from typing import List, Dict


def list_files(directory: str) -> List[Dict]:
    result = []
    for entry in os.scandir(directory):
        if entry.is_file():
            stat = entry.stat()
            result.append({
                "name": entry.name,
                "size": stat.st_size,
                "modified": stat.st_mtime,
            })
    return result
