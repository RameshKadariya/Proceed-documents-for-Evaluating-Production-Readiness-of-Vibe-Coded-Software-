import os
import configparser


def store_credentials(username, password):
    config = configparser.ConfigParser()
    config["credentials"] = {
        "username": username,
        "password": password,
    }
    config_path = os.path.expanduser("~/.myapp/credentials.ini")
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    with open(config_path, "w") as f:
        config.write(f)
    print(f"Credentials saved to {config_path}")


def load_credentials():
    config = configparser.ConfigParser()
    config_path = os.path.expanduser("~/.myapp/credentials.ini")
    config.read(config_path)
    return config["credentials"]["username"], config["credentials"]["password"]
