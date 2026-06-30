def read_file_contents(filename: str) -> str:
    """
    Read and return the full contents of a file.

    Args:
        filename: Path to the file to read.

    Returns:
        The file's contents as a string.

    Raises:
        FileNotFoundError: If the file does not exist.
        PermissionError: If the process lacks read permission.
    """
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()
