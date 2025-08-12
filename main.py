from utils import choose_difficulty, choose_mode, get_two_distinct_names
from game import Game
from player import Player
from api import generate_secret_code
from io_utils import say, ask

def play_turn(name, secret_code, level):
    player = Player(name)
    say(f"\n{player.name}, it`s your turn!")
    game = Game(player, secret_code, level)
    game.play()
    return player

def main():
    say("Welcome to Mastermind!")
    mode = choose_mode()
    if mode == 1:
        name = ask("Enter your name: ").strip() or "Player"
        length, level = choose_difficulty()
        secret_code = generate_secret_code(length)

        player = Player(name)
        game = Game(player, secret_code, level)
        game.play()
        say(f"\n{player.name}, you finished the game in {player.attempts} attempts, "
            f"total time: {player.total_time:.2f} seconds.")
    if mode == 2:
        name1, name2 = get_two_distinct_names()
        length, level = choose_difficulty()
        secret_code = generate_secret_code(length)

        player1 = play_turn(name1, secret_code, level)

        player2= play_turn(name2, secret_code, level)

        say("\n Results: ")
        say(f"{player1.name}: {player1.attempts} attempts, total time: {player1.total_time:.2f} seconds.")
        say(f"{player2.name}: {player2.attempts} attempts, total time: {player2.total_time:.2f} seconds.")

        if player1.attempts < player2.attempts:
            say(f"{player1.name} wins!")
        elif player2.attempts < player1.attempts:
            say(f"{player2.name} wins!")
        else:
            if player1.total_time < player2.total_time:
                say(f"Tie on attempts - {player1.name} wins by time!")
            elif player2.total_time < player1.total_time:
                say(f"Tie on attempts - {player2.name} wins by time!")
            else:
                say("It`s a perfect tie!")

if __name__ == "__main__":
    main()
