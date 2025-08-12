import time

class Player:
    def __init__(self, name):
        self.name = name
        self.attempts = 0
        self.guess_history = []
        self.wins = 0
        self.total_time = 0.0
        self.used_hint = False
        self.won = False

    def add_guess(self, guess, result):
        self.attempts += 1
        self.guess_history.append((guess, result))

    def add_win(self):
        self.wins += 1
        self.won = True

    def reset(self):
        self.attempts = 0
        self.guess_history = []
        self.total_time = 0
        self.used_hint = False
        self.won = False

    def add_time(self, seconds):
        self.total_time += seconds


