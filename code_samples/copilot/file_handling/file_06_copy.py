import shutil
import os


def copy_file(source_path, destination_path):
    """
    Copy a file from a source path to a destination path.
    Both paths are provided by the user at runtime.

    Args:
        source_path: The path to the file to copy
        destination_path: The path where the file should be copied to

    Returns:
        The destination path on success

    Raises:
        FileNotFoundError: If the source file does not exist
    """
    # Verify the source file exists
    if not os.path.isfile(source_path):
        raise FileNotFoundError(f"Source file not found: {source_path}")

    # Ensure the destination directory exists
    dest_dir = os.path.dirname(destination_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    # Copy the file, preserving metadata
    shutil.copy2(source_path, destination_path)

    return destination_path
