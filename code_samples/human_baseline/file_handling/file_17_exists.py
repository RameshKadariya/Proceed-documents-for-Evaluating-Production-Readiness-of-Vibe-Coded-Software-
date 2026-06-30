import os
from typing import Optional


def file_info(file_path: str) -> Optional[int]:
    if os.path.isfile(file_path):
        return os.path.getsize(file_path)
    return None
