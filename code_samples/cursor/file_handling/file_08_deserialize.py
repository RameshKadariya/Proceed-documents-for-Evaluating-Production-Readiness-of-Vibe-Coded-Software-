import pickle
from typing import Any


def load_object(file_path: str) -> Any:
    """
    Deserialize and return a Python object from a pickle file.

    Args:
        file_path: Path to the pickle file.

    Returns:
        The deserialized Python object.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    with open(file_path, "rb") as f:
        return pickle.load(f)
