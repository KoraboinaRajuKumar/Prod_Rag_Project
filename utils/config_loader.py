import yaml

def load_config(config_path: str="config/config.yaml") -> dict:
    """Load configuration from a YAML file."""
    with open(config_path, 'r') as file:
        config = yaml.safe_load(file)
    return config

# Testing function
if __name__ == "__main__":
    print(" Testing config loader...")
    try:
        config = load_config()
        print(" Config loaded successfully!")
        print(f" Config contents: {config}")
       
    except Exception as e:
        print(f" Error loading config: {e}")


