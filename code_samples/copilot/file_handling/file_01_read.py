def read_file_contents(filename):
    """
    Read the contents of a file specified by the user.

    Args:
        filename: The path to the file to read

    Returns:
        The file contents as a string

    Raises:
        FileNotFoundError: If the file does not exist
        IOError: If the file cannot be read
    """
    # Open the file in read mode with UTF-8 encoding
    with open(filename, "r", encoding="utf-8") as f:
        contents = f.read()
    return contents
