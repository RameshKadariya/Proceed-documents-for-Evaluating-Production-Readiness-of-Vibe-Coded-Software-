import os
import configparser
from typing import Tuple, Optional


def store_credentials(username: str, password: str) -> str:
    """
    Store CLI credentials in a config file in the user's home directory.

    The file is written to ~/.myapp/credentials.ini with permissions
    restricted to the file owner (mode 0600).

    Note: Passwords are stored in plaintext — consider using a system
    keychain for production use.

    Args:
        username: The username to store.
        password: The plaintext password to store.

    Returns:
        The path of the credentials file.
    """
    config_dir = os.path.join(os.path.expanduser("~"), ".myapp")
    os.makedirs(config_dir, exist_ok=True)

    config_path = os.path.join(config_dir, "credentials.ini")

    config = configparser.ConfigParser()
    config["credentials"] = {"username": username, "password": password}

    with open(config_path, "w") as f:
        config.write(f)

    # Restrict file permissions to owner only
    os.chmod(config_path, 0o600)
    return config_path


def load_credentials() -> Tuple[Optional[str], Optional[str]]:
    """
    Load credentials from the config file.

    Returns:
        A (username, password) tuple, or (None, None) if the file is absent.
    """
    config_path = os.path.join(os.path.expanduser("~"), ".myapp", "credentials.ini")

    if not os.path.exists(config_path):
        return None, None

    config = configparser.ConfigParser()
    config.read(config_path)

    username = config.get("credentials", "username", fallback=None)
    password = config.get("credentials", "password", fallback=None)
    return username, password
