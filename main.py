from time import sleep
from game import start_investigation

def title():
    print("""▄▄▄█████▓ ██░ ██ ▓█████     ██▓     ▒█████   █    ██  ██▒   █▓ ██▀███  ▓█████     ███▄ ▄███▓▓██   ██▓  ██████ ▄▄▄█████▓▓█████  ██▀███ ▓██   ██▓
▓  ██▒ ▓▒▓██░ ██▒▓█   ▀    ▓██▒    ▒██▒  ██▒ ██  ▓██▒▓██░   █▒▓██ ▒ ██▒▓█   ▀    ▓██▒▀█▀ ██▒ ▒██  ██▒▒██    ▒ ▓  ██▒ ▓▒▓█   ▀ ▓██ ▒ ██▒▒██  ██▒
▒ ▓██░ ▒░▒██▀▀██░▒███      ▒██░    ▒██░  ██▒▓██  ▒██░ ▓██  █▒░▓██ ░▄█ ▒▒███      ▓██    ▓██░  ▒██ ██░░ ▓██▄   ▒ ▓██░ ▒░▒███   ▓██ ░▄█ ▒ ▒██ ██░
░ ▓██▓ ░ ░▓█ ░██ ▒▓█  ▄    ▒██░    ▒██   ██░▓▓█  ░██░  ▒██ █░░▒██▀▀█▄  ▒▓█  ▄    ▒██    ▒██   ░ ▐██▓░  ▒   ██▒░ ▓██▓ ░ ▒▓█  ▄ ▒██▀▀█▄   ░ ▐██▓░
  ▒██▒ ░ ░▓█▒░██▓░▒████▒   ░██████▒░ ████▓▒░▒▒█████▓    ▒▀█░  ░██▓ ▒██▒░▒████▒   ▒██▒   ░██▒  ░ ██▒▓░▒██████▒▒  ▒██▒ ░ ░▒████▒░██▓ ▒██▒ ░ ██▒▓░
  ▒ ░░    ▒ ░░▒░▒░░ ▒░ ░   ░ ▒░▓  ░░ ▒░▒░▒░ ░▒▓▒ ▒ ▒    ░ ▐░  ░ ▒▓ ░▒▓░░░ ▒░ ░   ░ ▒░   ░  ░   ██▒▒▒ ▒ ▒▓▒ ▒ ░  ▒ ░░   ░░ ▒░ ░░ ▒▓ ░▒▓░  ██▒▒▒ 
    ░     ▒ ░▒░ ░ ░ ░  ░   ░ ░ ▒  ░  ░ ▒ ▒░ ░░▒░ ░ ░    ░ ░░    ░▒ ░ ▒░ ░ ░  ░   ░  ░      ░ ▓██ ░▒░ ░ ░▒  ░ ░    ░     ░ ░  ░  ░▒ ░ ▒░▓██ ░▒░ 
  ░       ░  ░░ ░   ░        ░ ░   ░ ░ ░ ▒   ░░░ ░ ░      ░░    ░░   ░    ░      ░      ░    ▒ ▒ ░░  ░  ░  ░    ░         ░     ░░   ░ ▒ ▒ ░░  
          ░  ░  ░   ░  ░       ░  ░    ░ ░     ░           ░     ░        ░  ░          ░    ░ ░           ░              ░  ░   ░     ░ ░     
                                                          ░                                  ░ ░                                       ░ ░     """)
    print("")
    sleep(1)
    print("Paris, one night in March. Four major jewels have vanished")
    print("from the Apollo Gallery of the Louvre Museum:")
    print("")
    print(" - The Queen's Necklace")
    print(" - The Imperial Diadem")
    print(" - The Bourbon Brooch")
    print(" - The Empress's Bracelet")
    print("")
    print("The museum is counting on you to uncover the truth.")
    input()

def main():
    name_entered = input("Enter the detective's name: ").strip()
    while len(name_entered) == 0:
        name_entered = input("Enter the detective's name: ").strip()
    detective = {
        "name": name_entered,
        "chapter": 1,
        "score": 0,
        "identified_suspects": [],
        "found_clues": []
        }
    title()
    sleep(1)
    print(f"Good evening, Detective {detective['name']}.")
    start_investigation(detective)

main()
