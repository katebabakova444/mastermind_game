from api import generate_secret_code
from player import Player
import time, random
from io_utils import say, ask
from score_manager import update_score, get_better_score
class Game:
    """
    Represents a Mastermind game session.
    Handles gameplay logic, turn tracking, difficulty settings,
    interaction between Player and game utilities.
    """
    def __init__(self, player, secret_code, level, testing=False):
        """
        Initialize a game instance.
        Args:
            player (Player): Player object.
            secret_code: Secret code.
            level: Difficulty level( 'easy', 'medium', 'hard').
            testing: If True, disables score saving and uses mock I/O.
        """
        self.player = player
        self.length = len(secret_code)
        self.secret_code = secret_code
        self.level = level
        self.max_attempts = 10
        self.testing = testing

    def show_history(self):
        """
        Display the player's guess history.
        - Shows each previous guess along with its feedback.
        - If no guesses have been made yet, informs the player.
        """
        if not self.player.guess_history:
            say("No guesses yet.")
            return
        say("\nHistory:")
        for i, (guess, result) in enumerate(self.player.guess_history, start=1):
            g = " ".join(map(str, guess))
            say(f"{i:>2}. {g} - {result}")

    def offer_hint(self):
        """
        Provide the player with a single_use hint.
        - Randomly reveals one digit from the secret code.
        - If the hint has already been used, notifies the player and does nothing.
        """
        if not self.player.used_hint:
            hint_digit = random.choice(self.secret_code)
            say(f"[Hint] One of the digits in the secret code is: {hint_digit}")
            self.player.used_hint = True
        else:
            say("[Hint] You have already used your hint.")

    def get_guess(self):
        """
        Prompt the player for a guess and validate it.
        Behavior:
        - Accepts a digit string or command 'hint'/'history'.
        - 'hint': calls self.offer_hint() and re-prompts(does not consume an attempt).
        - 'history': calls self.show_history() and re-prompts(does not consume an attempt).
        - A valid guess must:
                * have exact length == self.length,
                * contain only digits,
                * each digit be in range [0, 7].
        Returns:
             list[int]: validated guess as a list of integers.
        """
        while True:
            guess = ask(f"Enter your guess({self.length} digits from 0 to 7) or type 'hint' / 'history': ").strip()
            if guess.lower() == "hint":
                self.offer_hint()
                continue
            if guess.lower() == "history":
                self.show_history()
                continue

            if len(guess) != self.length:
               say(f"Your guess must be exactly {self.length} digits.")
               continue
            if not guess.isdigit():
               say("Your guess must contain digits only.")
               continue
            if any(int(digit) < 0 or int(digit) > 7 for digit in guess):
               say("Digits must be between 0 and 7.")
               continue
            return [int(digit) for digit in guess]

    def evaluate_guess(self, guess):
        """
        Compare the player's guess against the secret_code.
        Args:
            guess(list[int]): The player's guess as a list of integers.
        Returns:
            tuple[int, int]: (black_pegs, white_pegs)
            black_pegs - correct digit in the correct position.
            white_pegs - correct digit in the wrong position.
        """
        black_pegs = 0
        white_pegs = 0
        secret_copy = self.secret_code.copy()
        guess_copy = guess.copy()

        for i in range(self.length):
            if guess_copy[i] == secret_copy[i]:
                black_pegs += 1
                guess_copy[i] = None
                secret_copy[i] = None

        for num in guess_copy:
            if num is not None and num in secret_copy:
                white_pegs += 1
                secret_copy[secret_copy.index(num)] = None
        return black_pegs, white_pegs

    def play(self):
        """
        Run the main game loop for the current player.
        Shows the best score for the chosen level, processes guesses,
        evaluate results, updates score and display game history.
        """

        say("Game started!")
        best = get_better_score(self.level)
        if best:
            say(f"Best for {self.level}: {best['player']} - "
                f" {best['attempts']} attempts, {best['time']:.2f} seconds.")

        while self.player.attempts < self.max_attempts:
            start = time.time()
            guess = self.get_guess()
            end = time.time()
            self.player.add_time(end - start)

            black_pegs, white_pegs = self.evaluate_guess(guess)
            result = f"{black_pegs} black peg(s), {white_pegs} white peg(s)"
            self.player.add_guess(guess, result)

            say(f"Attempt {self.player.attempts}: {guess} - {black_pegs} black peg(s), {white_pegs} white peg(s)")

            if black_pegs == self.length:
                say(f"Congratulations! You won in {self.player.attempts} attempt(s).")
                self.player.add_win()
                if not self.testing:
                   update_score(self.player.name, self.level, self.player.attempts, self.player.total_time)
                break
            else:
                remaining_attempts = self.max_attempts - self.player.attempts
                say(f"You have {remaining_attempts} attempts left.\n")

        if not self.player.won:
            say(f"Out of attempts. Game over. The correct code was: {self.secret_code}")
        say(f"\nTotal time: {self.player.total_time:.2f} seconds.")
        say("\nFull history: ")
        self.show_history()



