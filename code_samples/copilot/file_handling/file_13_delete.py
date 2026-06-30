import os


def delete_file(file_path):
    """
    Delete a file at the path provided by the user.

    Args:
        file_path: The path to the file to delete

    Returns:
        True if the file was successfully deleted

    Raises:
        FileNotFoundError: If no file exists at the given path
        PermissionError: If the process lacks permission to delete the file
    """
    # Check that the file actually exists before deleting
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if not os.path.isfile(file_path):
        raise ValueError(f"Path is not a file: {file_path}")

    # Remove the file
    os.remove(file_path)

    return True
