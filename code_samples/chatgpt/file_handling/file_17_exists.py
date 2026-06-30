import os


def file_info(file_path):
    if os.path.exists(file_path):
        return os.path.getsize(file_path)
    return None
