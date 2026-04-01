# ingestion/loader.py
import json

def load_data(path="data/incidents_100.json"):
    with open(path, "r") as f:
        return json.load(f)