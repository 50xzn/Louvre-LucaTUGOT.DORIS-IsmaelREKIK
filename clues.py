from utils import load_file, sort_scores
from characters import CODES


def choose_clues(case_type):
    if case_type == 'fake_theft':
        return ['C01', 'C07', 'C09', 'C10']
    clues = ["C01", "C02", "C03", "C04", "C05", "C06", "C07"]
    if case_type == "frame_up":
        clues.append("C08")
    return clues

def _targets(role, truth):
    implicated, cleared =[],[]
    if role == 'alarm_bypass' or role == 'contradictory_testimony':
        if truth.get("accomplice") == None:
            if truth.get("main_culprit") != None:
                implicated.append(truth.get("main_culprit"))
        else:
            if truth.get("accomplice") != None:
                implicated.append(truth.get("accomplice"))
    elif role in ('glove_prints','timeline_gap'):
        if truth.get("main_culprit") != None:
            implicated.append(truth.get("main_culprit"))
    elif role == 'camera_footage':
        if truth.get("case_type") == "frame_up":
            if truth.get("innocent") != None:
                implicated.append(truth.get("innocent"))
        else:
            if truth.get("main_culprit") != None:
                implicated.append(truth.get("main_culprit"))
    elif role == 'frame_up':
        if truth.get("innocent") != None:
                implicated.append(truth.get("innocent"))
    elif role =='solid_alibi':
        for visitor in truth['base_scores']:
            if visitor != None and visitor[0] == "V" and visitor not in (truth.get("innocent"), truth.get("main_culprit")):
                cleared.append(visitor)
    elif role == "fake_theft":
        for visitor in truth['base_scores']:
            if visitor != None and visitor[0] == 'V':
                cleared.append(visitor)
    return implicated, cleared

def found_cards(detective: dict, truth: dict):
    clues = load_file("clues.json")
    codes = detective.get("found_clues", [])
    res = []
    for clue in clues:
        code = clue.get("id")
        if code in codes:
            implicated, cleared = _targets(clue.get("role", ""), truth)
            clue["implicated"] = implicated
            clue["cleared"] = cleared
            res.append(clue)
    return res

def analyze(detective: dict, truth: dict):
    scores = dict(truth["base_scores"])
    clue_cards = load_file("clues.json")
    for clue in detective["found_clues"]:
        role = None
        for card in clue_cards:
            if card["id"] == clue:
                role = card["role"]
        if role != None:
            implicated, cleared = _targets(role, truth)
            for character in implicated:
                if character in scores:
                    if scores[character] + 15 <= 100:
                        scores[character] += 15
                    else:
                        scores[character] = 100
            for character in cleared:
                if character in scores:
                    if scores[character] - 20 >= 0:
                        scores[character] -= 20
                    else:
                        scores[character] = 0
    hypotheses = []
    for character, score in scores.items():
        if score >= 70:
            hypotheses.append(f"The character {character} is highly suspicious, the search must focus on them")
        elif 45 <= score and score < 70:
            hypotheses.append(f"The character {character} is suspicious, he must be questioned as a priority")
        elif score <= 10:
            hypotheses.append(f"The character {character} is practically cleared")
    detective["hypotheses"] = hypotheses
    return scores    

def display_cards(detective, truth):
    cards = found_cards(detective, truth)
    for card in cards:
        print(f"{card.get('id')} : {card.get('text')}, ")

def display_scores(scores):
    sorted = sort_scores(scores)
    for code, score in sorted:
        name = CODES[code]
        print(f"{name}: {score}")
