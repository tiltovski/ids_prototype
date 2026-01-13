import json

def collect_events(path: str):
    with open(path, encoding="utf-8") as file:
        return json.load(file)