import yaml

def validate_yaml(content: str) -> bool:
    """Validates if the string is a valid YAML."""
    try:
        yaml.safe_load(content)
        return True
    except yaml.YAMLError:
        return False

def format_yaml(data: dict) -> str:
    """Formats a dictionary into a YAML string."""
    return yaml.dump(data, default_flow_style=False)

