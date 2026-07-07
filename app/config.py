import json

def load_config():
    with open("settings.json", "r") as f:
        return json.load(f)
