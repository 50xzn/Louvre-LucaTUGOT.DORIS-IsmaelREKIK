from utils import load_file


def _read_characters(file_name):
    data = load_file(file_name)
    characters = ()
    for person in data:
        characters = characters + ((person["code"], person["name"], person["role"]),)
    return characters


VISITORS = _read_characters("visitors.json")
EMPLOYEES = _read_characters("employees.json")

CODES = {}
for person in VISITORS + EMPLOYEES:
    CODES[person[0]] = person[1]
