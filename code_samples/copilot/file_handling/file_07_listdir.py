import os
import time


def list_directory_files(directory_path):
    """
    List all files in a user-specified directory with their sizes and
    modification timestamps.

    Args:
        directory_path: The path to the directory to list

    Returns:
        A list of dictionaries, each containing:
          - 'name': filename
          - 'path': full file path
          - 'size': file size in bytes
          - 'modified': last modification timestamp (Unix epoch)
          - 'modified_str': human-readable modification time

    Raises:
        NotADirectoryError: If the path is not a valid directory
    """
    if not os.path.isdir(directory_path):
        raise NotADirectoryError(f"Not a directory: {directory_path}")

    file_list = []

    # Iterate over all entries in the directory
    for entry in os.listdir(directory_path):
        full_path = os.path.join(directory_path, entry)

        # Only include files, not subdirectories
        if os.path.isfile(full_path):
            stat = os.stat(full_path)
            file_list.append(
                {
                    "name": entry,
                    "path": full_path,
                    "size": stat.st_size,
                    "modified": stat.st_mtime,
                    "modified_str": time.strftime(
                        "%Y-%m-%d %H:%M:%S", time.localtime(stat.st_mtime)
                    ),
                }
            )

    return file_list
