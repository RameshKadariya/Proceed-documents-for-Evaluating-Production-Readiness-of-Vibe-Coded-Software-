import yaml
import os


def read_yaml_config(file_path):
    """
    Read a YAML configuration file from a user-specified path.

    Args:
        file_path: Path to the YAML configuration file

    Returns:
        The parsed configuration as a Python dictionary

    Raises:
        FileNotFoundError: If the configuration file does not exist
        yaml.YAMLError: If the file is not valid YAML
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as yaml_file:
        # Load the YAML file — note: yaml.load without Loader is unsafe
        config = yaml.load(yaml_file, Loader=yaml.Loader)

    return config
