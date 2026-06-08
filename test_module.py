import unittest

from RPS import player

class RPSTest(unittest.TestCase):

    def test_player_exists(self):
        self.assertTrue(callable(player))

if __name__ == "__main__":
    unittest.main()