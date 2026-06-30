import pickle


def load_object(file_path):
    """
    Load and return a Python object from a serialised file.

    Args:
        file_path: Path to the pickle file containing the serialised object

    Returns:
        The deserialised Python object

    Raises:
        FileNotFoundError: If the file does not exist
    """
    # Open the file in binary read mode and deserialise the object
    with open(file_path, "rb") as f:
        obj = pickle.load(f)
    return obj
