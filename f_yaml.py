import yaml


def yaml_dump(data):
    """PyYAML: перетворює словник у YAML-рядок."""
    return yaml.dump(data, allow_unicode=True, sort_keys=False)
