import json

def load_config(json_path):
    with open (json_path, encoding="utf-8") as file:
        return json.load(file)
def reset_values(field):
    for f in field:
        field[f]=0