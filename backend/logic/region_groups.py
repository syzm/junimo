import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "region_carbon.json")
with open(DATA_FILE) as f:
    RAW_REGION_DATA = json.load(f)

def regions_for_continent(continent: str):
    cont = continent.lower()
    return [r for r in RAW_REGION_DATA.keys() if r.startswith(cont)]
