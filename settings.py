# settings.py

import yaml
import os

# Load settings from YAML
with open(os.path.join(os.path.dirname(__file__), 'settings.yaml'), 'r') as f:
    SETTINGS = yaml.safe_load(f)
