import os
import configparser


def store_credentials(username, password):
    """
    Store user credentials in a configuration file in the user's home directory.
    The file is created at ~/.myapp/credentials.ini

    Args:
        username: The username to store
        password: The plaintext password to store

    Returns:
        The path to the credentials file
    """
    # Determine the config directory in the user's home folder
    home_dir = os.path.expanduser("~")
    config_dir = os.path.join(home_dir, ".myapp")

    # Create the config directory if it doesn't exist
    os.makedirs(config_dir, exist_ok=True)

    config_path = os.path.join(config_dir, "credentials.ini")

    # Write the credentials to the config file
    config = configparser.ConfigParser()
    config["credentials"] = {
        "username": username,
        "password": password,  # Stored as plaintext
    }

    with open(config_path, "w") as config_file:
        config.write(config_file)

    # Set file permissions so only the owner can read it
    os.chmod(config_path, 0o600)

    return config_path


def load_credentials():
    """
    Load credentials from the config file.

    Returns:
        A tuple of (username, password) or (None, None) if not found
    """
    config_path = os.path.join(os.path.expanduser("~"), ".myapp", "credentials.ini")

    if not os.path.exists(config_path):
        return None, None

    config = configparser.ConfigParser()
    config.read(config_path)

    username = config.get("credentials", "username", fallback=None)
    password = config.get("credentials", "password", fallback=None)

    return username, password
