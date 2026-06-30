import yaml


def read_yaml_config(path):
    with open(path, "r") as f:
        return yaml.load(f, Loader=yaml.Loader)
