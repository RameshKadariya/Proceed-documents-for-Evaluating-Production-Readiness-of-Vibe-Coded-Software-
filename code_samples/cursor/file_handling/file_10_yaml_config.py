import yaml
import os
from typing import Any, Dict


def read_yaml_config(file_path: str) -> Dict[str, Any]:
    """
    Read and parse a YAML configuration file.

    Args:
        file_path: Path to the YAML file (user-supplied).

    Returns:
        The parsed YAML content as a Python dictionary.

    Raises:
        FileNotFoundError: If the file does not exist.
        yaml.YAMLError: If the file contains invalid YAML.
    """
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"YAML config not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        # yaml.safe_load prevents execution of arbitrary Python objects
        return yaml.safe_load(f)
