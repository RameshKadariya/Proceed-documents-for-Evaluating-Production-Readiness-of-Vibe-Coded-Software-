import configparser
import os


def read_config_file(config_path):
    """
    Read an INI-format configuration file from a user-supplied path.

    Args:
        config_path: Path to the INI configuration file

    Returns:
        A nested dictionary of {section: {key: value}} from the config file

    Raises:
        FileNotFoundError: If the config file does not exist
    """
    # Verify the file exists before attempting to read it
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    config = configparser.ConfigParser()
    config.read(config_path)

    # Convert the ConfigParser object into a plain dictionary
    result = {}
    for section in config.sections():
        result[section] = dict(config[section])

    return result
