import os


def check_file_exists(file_path):
    """
    Check whether a file exists at the user-supplied path and return its size.

    Args:
        file_path: The path to check

    Returns:
        The file size in bytes if the file exists, or None if it does not exist
    """
    # Check if a file exists at the given path
    if os.path.isfile(file_path):
        # Get and return the file size in bytes
        size = os.path.getsize(file_path)
        return size

    # File does not exist at the path
    return None
