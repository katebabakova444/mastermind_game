import unittest
from unittest.mock import patch
from itertools import cycle
from game import Game
from player import Player

class TestGame(unittest.TestCase):
    def test_evaluate_guess_exact_match(self):
        secret = [1, 2, 3, 4]
        guess = [1, 2, 3, 4]
        game = Game(player=None, secret_code=secret, level="easy", testing=True)
        black_pegs, white_pegs = game.evaluate_guess(guess)
        self.assertEqual(black_pegs, 4)
        self.assertEqual(white_pegs, 0)
    def test_win_condition(self):
        player = Player("Test")
        secret = [1, 2, 3, 4]
        guess = [1, 2, 3, 4]
        game = Game(player, secret_code=secret, level="easy", testing=True)
        black_pegs, white_pegs = game.evaluate_guess(guess)
        self.assertEqual(black_pegs, 4)
        self.assertEqual(white_pegs, 0)
    @patch("game.ask", side_effect=["1234"])
    @patch("game.say")
    def test_play_win(self, mock_ask, mock_say):
        player = Player("Test")
        secret_code = [1, 2, 3, 4]
        game = Game(player, secret_code, level="easy", testing=True)
        game.length = 4
        game.play()
        self.assertEqual(player.attempts, 1)
        self.assertTrue(player.won)

if __name__ == "__main__":
    unittest.main()





