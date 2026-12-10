import json
import os
import time
from utils import path, load_file, write_json


def check():
    if not os.path.exists(path("savegame.json")):
        return False
    with open(path("savegame.json"), "r", encoding="utf-8") as f:
        content = f.read()
    if content.strip() == "":
        return False
    data = json.loads(content)
    for key in ("detective", "context", "truth"):
        if key not in data or data[key] is None:
            return False
    return True


def load():
    data = load_file("savegame.json")
    return data["detective"], data["context"], data["truth"]


def save(detective, context, truth):
    data = {
        "detective": detective,
        "context": context,
        "truth": truth,
        "saved_at": time.strftime("%d/%m/%Y %H:%M:%S")
    }
    write_json(data, "savegame.json")


def erase():
    data = {
        "detective": None,
        "context": None,
        "truth": None,
        "saved_at": None
    }
    write_json(data, "savegame.json")
