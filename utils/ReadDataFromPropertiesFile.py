import os
from pathlib import Path

def load_properties(filename='application.properties'):
    """
    Load properties from a .properties file relative to this script.
    """
    # Project root (assuming utils/ is a sibling of tests/)
    #project_root = Path(__file__).resolve().parent.parent


    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # File located in the root of the project
    file_path_str = os.path.join(root_dir, filename)
    file_path = Path(file_path_str)  # convert string to Path

    # Full path to the properties file
    #file_path = project_root / filename
    print("file_path -->", file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Properties file not found: {file_path}")

    prop_dict = {}
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                key, value = line.split('=', 1)   # safer split
                prop_dict[key.strip()] = value.strip()

    return prop_dict


# Load properties on module import
prop_dict = load_properties()
print("properties_dict -->", prop_dict)

# Optional: constants for easy access
BASE_URL = prop_dict.get('base_url')


if __name__ == '__main__':
    print(BASE_URL)
