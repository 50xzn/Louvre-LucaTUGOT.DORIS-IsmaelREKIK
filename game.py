import random
import time
from utils import load_file, write_json, add_to_log
from character import VISITORS, EMPLOYEES, CODES
import savegame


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
    print(f"Clues found ({len(detective['found_clues'])}/7): {', '.join(detective['found_clues'])}")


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


def start_investigation(detective):
    truth = None
    context = None
    if savegame.check():
        answer = input("A saved investigation exists. Resume it? (y/n): ").strip().lower()
        while answer not in ("y", "n"):
            answer = input("Please answer y or n: ").strip().lower()
        if answer == "y":
            detective, context, truth = savegame.load()
            _display_status(detective, truth)
            press_enter()
    if truth is None:
        truth = _generate_game()
        context = {"interrogated": []}
        add_to_log(f"New investigation started by Detective {detective['name']}.")

    chapters = {1: _chapter1}
    while detective["chapter"] <= 6:
        if detective["chapter"] not in chapters:
            print(f"\nChapter {detective['chapter']} is not available yet. Your progress is saved.")
            return
        chapters[detective["chapter"]](detective, context, truth)
        savegame.save(detective, context, truth)

    savegame.erase()
