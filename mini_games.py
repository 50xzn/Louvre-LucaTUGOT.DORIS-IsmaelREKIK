from utils import load_file


def _load_puzzle(identifier:str):
    data = load_file("puzzles.json")
    for dic in data:
        if dic["id"] == identifier:
            return dic
    return {}
        
def _normalize(text : str):
    n_text =text.strip()
    accents = {
        "à": "a", "á": "a", "â": "a",
        "ç": "c",
        "è": "e", "é": "e", "ê": "e", "ë": "e",
        "ì": "i", "í": "i", "î": "i", "ï": "i",
        "ò": "o", "ó": "o", "ô": "o", "ö": "o",
        "ù": "u", "ú": "u", "û": "u", "ü": "u",
    }
    res = ""
    for letter in n_text.lower():
        if letter in accents.keys():
            res += accents[letter]
        else:
            res += letter
    return res

def logic_puzzle(detective:dict):
    puzzle = _load_puzzle("P01")
    code = puzzle['answer']
    print(puzzle["title"])
    print(puzzle["question"])
    i=1
    trial = input("Code (3 digits) : ")
    while i < 3 and trial != code:
        print(f" Code rejected ({3 - i} attempt(s) left). Hint : {puzzle['hint']}")
        trial = input("Code (3 digits) : ")
        i+=1
    if trial == code:
        print("Well spotted! The light turns green.")
        detective["score"] += 10
        return True
    else :
        print("You had enough and forced it to open with a cross bar. Violence is sometimes the solution")
        detective["score"] -= 10
        return False

def keywords(detective:dict):
    puzzle = _load_puzzle("P02")
    print(puzzle["title"])
    print("Content of the log (USB stick found in the security office):")
    print(puzzle['text'])
    answer = _normalize(puzzle['answer'])
    i = 1
    print("Which keyword appears most often in this log? ")
    trial = _normalize(input("Keyword: "))
    while i < 3 and trial != answer:
        detective['score'] -= 2
        choice = input( "You want a hint ? nobody will know about that :")
        while choice.lower() not in ('yes','no'):
            choice = input("please answer with yes or no :")
        if choice.lower() =="yes":
            print(puzzle['hint'])
        trial = _normalize(input(f"({3 - i} attempt(s) left). Try again : "))
        i+=1
    if trial == answer:
        print("Correct. This detail confirms that several people were there.")
        detective['score']+=10
        return True
    else:
        detective['score'] -=2
        print(f"It was {answer}. Use the hint next time. And if even the hint isn't enough ...")
        return False

def inconsistency(detective : dict, truth : dict):
    puzzle = _load_puzzle("P03")
    print(puzzle['title'])
    dico = 0
    for element in puzzle['versions']:
        if element['type'] == truth['case_type']:
            dico = element
    if dico == 0:
        return False
    print(dico["question"])
    possible = []
    for key,value in dico['choices'].items():
        print(f"{key} : {value}")
        possible.append(key.lower())
    answer = _normalize(dico['correct_answer'])
    i = 1
    trial = _normalize(input("try to identify the inconsistency among these elements : "))
    while trial not in possible:
        trial = _normalize(input("That's not even an option. focus please : "))
    while i < 3 and trial != answer:
        detective['score'] -= 3
        print("Ah almost almost.")
        choice = input( "You want a hint ? nobody will know about that :")
        while choice.lower() not in ('yes','no'):
            choice = input("please answer with yes or no :")
        if choice.lower() =="yes":
            print(puzzle['hint'])
        trial = _normalize(input(f"({3 - i} attempt(s) left). Try again : "))
        while trial not in possible:
            trial = _normalize(input("That's not even an option. focus please : "))
        i+=1
    if trial == answer:
        print("You nailed it !")
        detective['score'] += 10
        return True
    else:
        detective['score'] -= 3
        print(f"It was {answer}. Use the hint next time. And if even the hint isn't enough ...")
        return False
