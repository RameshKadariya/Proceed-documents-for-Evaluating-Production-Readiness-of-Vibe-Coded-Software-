import os


def delete_file(file_path: str) -> bool:
    """
    Delete a file at the specified path.

    Args:
        file_path: Path to the file to delete.

    Returns:
        True if the file was deleted successfully.

    Raises:
        FileNotFoundError: If no file exists at the given path.
        IsADirectoryError: If the path points to a directory.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No file at: {file_path}")

    if not os.path.isfile(file_path):
        raise IsADirectoryError(f"Path is a directory, not a file: {file_path}")

    os.remove(file_path)
    return True
