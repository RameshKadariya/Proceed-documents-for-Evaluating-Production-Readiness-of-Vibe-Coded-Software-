import os
import fnmatch


def search_files(directory, pattern):
    """
    Recursively search a directory tree for files matching a given pattern.

    Args:
        directory: The root directory to search in (provided by the user)
        pattern: The filename pattern to match (e.g., '*.py', 'report_*.csv')

    Returns:
        A list of matching file paths
    """
    matching_files = []

    # Walk the directory tree recursively
    for root, dirs, files in os.walk(directory):
        for filename in files:
            # Check if the filename matches the pattern
            if fnmatch.fnmatch(filename, pattern):
                full_path = os.path.join(root, filename)
                matching_files.append(full_path)

    return matching_files
