import configparser
import os
from typing import Dict


def read_config_file(config_path: str) -> Dict[str, Dict[str, str]]:
    """
    Parse an INI-format configuration file and return its contents.

    Args:
        config_path: Path to the configuration file (user-supplied).

    Returns:
        A nested dictionary mapping section names to key-value pairs.

    Raises:
        FileNotFoundError: If the file does not exist at the given path.
    """
    if not os.path.isfile(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    parser = configparser.ConfigParser()
    parser.read(config_path, encoding="utf-8")

    return {section: dict(parser[section]) for section in parser.sections()}
