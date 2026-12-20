import random
import time
from utils import load_file, write_json, add_to_log
from characters import VISITORS, EMPLOYEES, CODES
import savegame
from clues import choose_clues
from mini_games import logic_puzzle, keywords
from investigation import interrogate


CASE_TYPES = ["single_thief", "thief_with_accomplice", "frame_up", "fake_theft"]


def press_enter():
    input("\nPress Enter to continue…")

def _generate_game():
    case_type = random.choice(CASE_TYPES)
    visitor_codes = [person[0] for person in VISITORS]
    employee_codes = [person[0] for person in EMPLOYEES]

    main_culprit = None
    accomplice = None
    innocent = None
    if case_type != "fake_theft":
        main_culprit = random.choice(visitor_codes)
    if case_type == "thief_with_accomplice":
        accomplice = random.choice(employee_codes)
    if case_type == "frame_up":
        others = [code for code in visitor_codes if code != main_culprit]
        innocent = random.choice(others)

    total = 0
    for item in load_file("stolen_items.json"):
        total = total + item["estimated_value"]

    base_scores = {}
    for code in visitor_codes + employee_codes:
        base_scores[code] = random.randint(5, 30)

    truth = {
        "main_culprit": main_culprit,
        "accomplice": accomplice,
        "case_type": case_type,
        "innocent": innocent,
        "initial_theft_value": total,
        "base_scores": base_scores
    }
    write_json(truth, "game_truth.json")
    return truth

def _display_status(detective, truth):
    names = [CODES[code] for code in detective["identified_suspects"]]
    print(f"--- Investigation status — Chapter {detective['chapter']} ---")
    print(f"Detective's score: {detective['score']}")
    print(f"Identified suspects ({len(names)}/{len(VISITORS)}): {', '.join(names)}")
    print(f"Clues found ({len(detective['found_clues'])}/{len(choose_clues(truth['case_type']))}): {', '.join(detective['found_clues'])}")

def _collect_clue(detective: dict, code: str, truth: dict):
    if code in choose_clues(truth["case_type"]) and code not in detective["found_clues"]:
        detective["found_clues"].append(code)
        print(f" [+ Clue {code} added to your file]")

def _chapter1(detective, context, truth):
    print("==============================================================")
    print("CHAPTER 1 — DISCOVERY OF THE THEFT")
    print("==============================================================")
    print()
    print("Paris, 8:05 a.m. A cold March night has just ended.")
    print("The phone rings: the director of the Louvre Museum is on the line.")
    print()
    print(f"“Detective {detective['name']}, you must come immediately! Last night, the Apollo Gallery")
    print("was robbed. Four major pieces have disappeared.”")
    print()
    time.sleep(1)
    print("List of missing pieces:")
    total = 0
    for item in load_file("stolen_items.json"):
        print(f"  • {item['id']} — {item['name']} — display case {item['display_case']}, "
              f"{item['location']} — €{item['estimated_value']:,}")
        total = total + item["estimated_value"]
    print(f"  Total estimated value: €{total:,}")
    print()
    print("You reach the Apollo Gallery: four empty display cases, a disabled alarm")
    print("system and staff in shock. The investigation begins.")
    add_to_log(f"Chapter 1: Detective {detective['name']} discovers the theft of the four jewels.")
    detective["chapter"] = 2
    press_enter()

def _chapter2(detective: dict, context: dict, truth: dict):
    print("==============================================================")
    print("CHAPTER 2 — CRIME SCENE INSPECTION")
    print("==============================================================")
    print()
    print("The scene is sealed off with police tape. You examine the display cases:")
    print("the locks of V12, V14, V16 and V18 show recent micro-scratches.")
    print("and the alarm system was disabled from 11:52 p.m. to 12:01 a.m.")
    _collect_clue(detective, "C01", truth)
    print()
    print("Only someone who knew the maintenance code could have done this.")
    print("The director gives you access: “Open the camera room to review last night's")
    print("recordings.”")
    print()
    print()
    print("--- LOGIC PUZZLE ---")
    logic_puzzle(detective)
    print("The camera room is open. The footage is being copied; analyzing it will")
    print("take a few hours (it will be available in chapter 4).")
    add_to_log(f"Chapter 2: Detective {detective['name']} opens the camera room.")
    detective["chapter"] = 3
    press_enter()

def _chapter3(detective : dict, context: dict, truth: dict):
    print("==============================================================")
    print("CHAPTER 3 — INTERROGATIONS")
    print("==============================================================")
    print()
    print("Seven visitors were in the museum during the night:")
    visi_code = []
    for code, name, role in VISITORS:
        print(f"{code} - {name} ({role})")
        visi_code.append(code)
    print("Five employees were on duty:")
    empl_code = []
    for code, name, role in EMPLOYEES:
        print(f"{code} - {name} ({role})")
        empl_code.append(code)
    print("Question the people one by one. Type a code (V01 to V07, E01 to E05),")
    print("'help' to show the list again, or 'next' to move on to the next chapter.")
    continu= True
    while continu:
        entry = input('Code: ')
        if entry == 'help':
            maxi_v, val = visi_code[0], visi_code[0][-2:]
            for element in visi_code:
                if val < element[-2:]:
                    maxi_v, val = element, element[-2:]
            mini_v, val = visi_code[0], visi_code[0][-2:]
            for element in visi_code:
                if val > element[-2:]:
                    mini_v, val = element, element[-2:]
            maxi_e, val = empl_code[0], empl_code[0][-2:]
            for element in empl_code:
                if val < element[-2:]:
                    maxi_e, val = element, element[-2:]
            mini_e, val = empl_code[0], empl_code[0][-2:]
            for element in empl_code:
                if val > element[-2:]:
                    mini_e, val = element, element[-2:]
            print(f"Visitors : {mini_v} to {maxi_v}. Employees: {mini_e} to {maxi_e}")
        elif entry.upper() in visi_code or entry.upper() in empl_code:
            interrogate(detective, entry.upper(), truth, context)
        elif entry == 'next':
            print("Before you leave the museum, a guard hands you the night log found on a USB")
            print("stick in the security office.")
            _collect_clue(detective, "C03", truth)
            print("--- KEYWORD SEARCH ---")
            test = keywords(detective)
            if test :
                _collect_clue(detective, "C04", truth)
            print()
            print("By cross-checking the statements, you spot a clear contradiction.")
            _collect_clue(detective, "C05", truth)
            add_to_log(f"Chapter 3: Detective {detective['name']} did the interrogation.")
            detective["chapter"] = 4
            press_enter()
            continu = False
        else:
            print("ERROR, try again")

def start_investigation(detective):
    truth = None
    context = None
    if savegame.check():
        answer = input("A saved investigation exists. Resume it? (yes/no): ").strip().lower()
        while answer not in ("yes", "no"):
            answer = input("Please answer yes or no: ").strip().lower()
        if answer == "yes":
            detective, context, truth = savegame.load()
            _display_status(detective, truth)
            press_enter()
    if truth is None:
        truth = _generate_game()
        context = {"interrogated": []}
        add_to_log(f"New investigation started by Detective {detective['name']}.")

    chapters = {1: _chapter1, 2: _chapter2, 3: _chapter3}
    while detective["chapter"] <= 6:
        if detective["chapter"] not in chapters:
            print(f"\nChapter {detective['chapter']} is not available yet. Your progress is saved.")
            return
        chapters[detective["chapter"]](detective, context, truth)
        savegame.save(detective, context, truth)
    savegame.erase()
