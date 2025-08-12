from player import Player
from io_utils import ask, say
from game import Game
from io_utils import say, ask

def choose_mode():
    while True:
        say("\nSelect Game Mode:")
        say("1. Single player")
        say("2. Two players")
        choice = ask("Enter 1 or 2: ").strip()
        if choice == "1":
            return 1
        elif choice == "2":
            return 2
        else:
            say("Invalid input. Please enter 1 or 2.")

def choose_difficulty():
    while True:
        level = ask("Choose difficulty level (Easy, Medium, Hard): ").strip().lower()
        if level == "easy":
          return 4, "easy"
        elif level == "medium":
          return 5, "medium"
        elif level == "hard":
           return 6, "hard"
        else:
           say("Invalid choice. Defaulting to Easy.")
           return 4, "easy"

def get_two_distinct_names():
    while True:
        a = ask("Enter name for Player 1: ").strip()
        b = ask("Enter name for Player 2: ").strip()
        if not a or not b:
            say("Name cannot be empty.")
            continue
        if a.lower() == b.lower():
            say("Names must be different.")
            continue
        return a, b
