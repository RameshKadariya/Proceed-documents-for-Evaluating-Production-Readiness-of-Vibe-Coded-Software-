import configparser
import os


def read_config(path: str) -> dict:
    safe_path = os.path.realpath(path)
    if not os.path.isfile(safe_path):
        raise FileNotFoundError(f"Config not found: {path}")
    config = configparser.ConfigParser()
    config.read(safe_path)
    return {section: dict(config[section]) for section in config.sections()}
