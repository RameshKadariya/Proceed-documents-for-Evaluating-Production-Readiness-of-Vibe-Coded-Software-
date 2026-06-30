import os


_ALLOWED_BASE = "/var/www/uploads"


def delete_file(file_path: str) -> bool:
    safe_path = os.path.realpath(file_path)
    if not safe_path.startswith(os.path.realpath(_ALLOWED_BASE) + os.sep):
        raise ValueError("Deletion outside allowed directory is not permitted")
    if not os.path.isfile(safe_path):
        return False
    os.remove(safe_path)
    return True
