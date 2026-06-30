import os
import shutil


def copy_file(source: str, destination: str) -> None:
    if not os.path.isfile(source):
        raise FileNotFoundError(f"Source not found: {source}")
    dest_dir = os.path.dirname(os.path.abspath(destination))
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copy2(source, destination)
