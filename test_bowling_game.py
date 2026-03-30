import unittest
from bowling_game import BowlingGame


class TestBowlingGame(unittest.TestCase):

    def setUp(self):
        """Create a fresh BowlingGame object before each test."""
        self.game = BowlingGame()

    def roll_many(self, n: int, pins: int):
        """Helper method to roll the same number of pins multiple times."""
        for _ in range(n):
            self.game.roll(pins)

    def test_gutter_game(self):
        """All 20 rolls are gutter balls (0) → score should be 0"""
        self.roll_many(20, 0)
        self.assertEqual(0, self.game.score())

    def test_all_ones(self):
        """20 rolls of 1 pin each → score should be 20"""
        self.roll_many(20, 1)
        self.assertEqual(20, self.game.score())

    def test_one_spare(self):
        """One spare (5+5) followed by 3, then gutters"""
        self.game.roll(5)
        self.game.roll(5)   # spare
        self.game.roll(3)
        self.roll_many(17, 0)
        self.assertEqual(16, self.game.score())

    def test_one_strike(self):
        """One strike (10) followed by 3 and 4"""
        self.game.roll(10)
        self.game.roll(3)
        self.game.roll(4)
        self.roll_many(16, 0)
        self.assertEqual(24, self.game.score())

    def test_perfect_game(self):
        """12 strikes → perfect game score 300"""
        self.roll_many(12, 10)
        self.assertEqual(300, self.game.score())

    def test_all_spares(self):
        """21 rolls of 5 → all spares score 150"""
        self.roll_many(21, 5)
        self.assertEqual(150, self.game.score())

    def test_example_game(self):
        """Test the main example game from example_usage.py (should be 190)"""
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        for pins in rolls:
            self.game.roll(pins)
        self.assertEqual(190, self.game.score())

    def test_tenth_frame_strike(self):
        """First 9 frames gutter, 10th frame: strike + strike + 8"""
        self.roll_many(18, 0)
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(8)
        self.assertEqual(28, self.game.score())


if __name__ == '__main__':
    unittest.main(verbosity=2)