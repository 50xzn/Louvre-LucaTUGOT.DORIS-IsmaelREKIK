def choose_clue(case_type):
    if case_type == 'fake_theft':
        return [C01, C07, C09, C010]
    clues = ["C01", "C02", "C03", "C04", "C05", "C06", "C07"]
    if case_type == "frame_up":
        clues.append("C08")
    return clues

def _targets(role, truth):
    implicated, cleared =[],[]
    if role == 'alarm_bypass' or role == 'contradictory_testimony':
        if truth.get("accomplice") == None:
            implicated.append(truth.get("main_culprit"))
        else:
            implicated.append(truth.get("main_culprit"))
    elif role in ('glove_prints','timeline_gap'):
        implicated.append(truth.get("main_culprit"))
    elif role == 'camera_footage':
        if truth.get("case_type") == "frame_up":
            implicated.append(truth.get("innocent"))
        else:
            implicated.append(truth.get("main_culprit"))
    elif role == 'frame_up':
        implicated.append(truth.get("innocent"))
    elif role =='solid_alibi':
        for visitor in truth['base_scores']:
            if visitor not in (truth.get("innocent"), truth.get("innocent")):
                cleared.append(visitor)
    elif role == "fake_theft":
        for visitor in truth['base_scores']:
            if visitor not in (truth.get("innocent"), truth.get("innocent"), truth.get("accomplice")):
                cleared.append(visitor)
    return implicated, cleared

def found_cards(detective, truth):

def analyze(detective, truth):

def display_cards(detective, truth):

def display_scores(scores):


