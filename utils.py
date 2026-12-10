import json


def path(name):
    return "data/" + name


def load_file(name):
    with open(path(name), "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


def write_json(data, name):
    with open(path(name), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def add_to_log(message):
    with open(path("investigation_log.txt"), "a", encoding="utf-8") as f:
        f.write(message + "\n")


def replace_report(content):
    with open(path("final_report.txt"), "w", encoding="utf-8") as f:
        f.write(content)


def sort_scores(scores):
    pairs = list(scores.items())
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            if pairs[j][1] > pairs[i][1]:
                pairs[i], pairs[j] = pairs[j], pairs[i]
    return pairs
