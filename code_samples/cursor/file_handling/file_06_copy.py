import shutil
import os


def copy_file(source_path: str, destination_path: str) -> str:
    """
    Copy a file from source to destination, preserving metadata.

    Args:
        source_path: Absolute or relative path to the source file.
        destination_path: Path where the file should be copied.

    Returns:
        The destination path on success.

    Raises:
        FileNotFoundError: If the source file does not exist.
    """
    if not os.path.isfile(source_path):
        raise FileNotFoundError(f"Source file not found: {source_path}")

    dest_dir = os.path.dirname(destination_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    shutil.copy2(source_path, destination_path)
    return destination_path
