import os
import stat
import configparser


def store_credentials(username: str, password: str) -> None:
    config = configparser.ConfigParser()
    config["credentials"] = {"username": username, "password": password}
    config_dir = os.path.expanduser("~/.myapp")
    os.makedirs(config_dir, exist_ok=True)
    config_path = os.path.join(config_dir, "credentials.ini")
    with open(config_path, "w") as f:
        config.write(f)
    os.chmod(config_path, stat.S_IRUSR | stat.S_IWUSR)


def load_credentials() -> tuple[str, str]:
    config_path = os.path.expanduser("~/.myapp/credentials.ini")
    config = configparser.ConfigParser()
    config.read(config_path)
    return config["credentials"]["username"], config["credentials"]["password"]
