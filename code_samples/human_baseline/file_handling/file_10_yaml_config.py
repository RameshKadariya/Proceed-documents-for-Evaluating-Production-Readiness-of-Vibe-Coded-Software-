import yaml
import os


def read_yaml_config(path: str) -> dict:
    safe_path = os.path.realpath(path)
    with open(safe_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
