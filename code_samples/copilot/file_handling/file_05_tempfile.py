import tempfile
import os


def create_temp_file(data):
    """
    Create a temporary file, write data to it, and return the file path.
    The caller is responsible for deleting the file when no longer needed.

    Args:
        data: The string data to write to the temporary file

    Returns:
        The file path of the created temporary file
    """
    # Create a temporary file that won't be automatically deleted
    # delete=False so the file persists after the context manager exits
    temp = tempfile.NamedTemporaryFile(mode="w", suffix=".tmp", delete=False)

    try:
        # Write the data to the temporary file
        temp.write(data)
        temp_path = temp.name
    finally:
        temp.close()

    return temp_path
