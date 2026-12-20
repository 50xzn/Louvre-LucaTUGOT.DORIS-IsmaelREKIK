from characters import EMPLOYEES, VISITORS
from utils import load_file
from random import choice, randint

def find_person(code : str):
    if not code:
        return (None, None, None)
    if code[0] == 'E':
        category = "employee"
        return(category, EMPLOYEES[int(code[-2:])-1][1], EMPLOYEES[int(code[-2:])-1][2])
    elif code[0] == 'V':
        category = "visitor"
        return(category, VISITORS[int(code[-2:])-1][1], VISITORS[int(code[-2:])-1][2])
    return(None, None, None)

def interrogate(detective : dict, code : str, truth :dict, context : dict):
    person = find_person(code)
    if person[0] == None:
        return
    testimonies = load_file("testimonies.json")
    innocent,guilty = [],[]
    for element in testimonies:
        if element['name'] == person[1]:
            innocent,guilty = element['innocent'], element['guilty']
    number = randint(1, 10)
    print(f"You question {person[1]}, {person[2]} (present last night).")
    print(f"    {person[1]} states :", end=' ')
    if code != None and code in (truth.get('main_culprit'), truth.get('accomplice')):
        print(choice(guilty))
        if number <= 3:
            print("Body language: the witness is calm and answers precisely")
        else:
            print("Body language: the witness is nervous and stutters")
    else:
        print(choice(innocent))
        if number <= 3:
            print("Body language: the witness is nervous and stutters")
        else:
            print("Body language: the witness is calm and answers precisely")
    if code not in context['interrogated']:  
        context['interrogated'].append(code)
        detective["score"]+=5
    if person[0] == 'visitor' and code not in detective['identified_suspects']:
        detective['identified_suspects'].append(code)
