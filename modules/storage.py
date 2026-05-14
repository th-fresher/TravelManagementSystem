import json

def save_records(records):

    with open("data/records.json", "w") as file:
        json.dump(records, file, indent=4)

def load_records():

    with open("data/records.json", "r") as file:
        records = json.load(file)

    return records

