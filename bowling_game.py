"""
Bowling Game Implementation

Module for calculating scores in a 10-pin bowling game based on standard rules.

Business Rules Summary:
- 10 frames per game
- Strike: all 10 pins on first ball → bonus = next two balls
- Spare: 10 pins over two balls → bonus = next one ball
- 10th frame allows up to 3 balls if strike or spare
- Maximum score: 300 (perfect game)
"""

class BowlingGame:
    """Represents a 10-pin bowling game and calculates its score."""

    def __init__(self):
        """Initialize a new bowling game."""
        self.rolls = []

    def roll(self, pins: int) -> None:
        """
        Record the number of pins knocked down in a roll.

        Args:
            pins (int): Pins knocked down (must be 0-10)

        Raises:
            ValueError: If pins value is invalid
        """
        if not 0 <= pins <= 10:
            raise ValueError("Pins must be between 0 and 10 inclusive.")
        self.rolls.append(pins)

    def score(self) -> int:
        """
        Calculate and return the total score for the completed game.

        Returns:
            int: Total score according to bowling rules
        """
        score = 0
        roll_index = 0

        for frame in range(10):          # Process all 10 frames
            if self._is_strike(roll_index):
                score += 10 + self._strike_bonus(roll_index)
                roll_index += 1
            elif self._is_spare(roll_index):
                score += 10 + self._spare_bonus(roll_index)
                roll_index += 2
            else:
                score += self._sum_of_balls_in_frame(roll_index)
                roll_index += 2

        return score

    def _is_strike(self, roll_index: int) -> bool:
        """Return True if the roll at roll_index is a strike."""
        return roll_index < len(self.rolls) and self.rolls[roll_index] == 10

    def _is_spare(self, roll_index: int) -> bool:
        """Return True if two consecutive rolls form a spare."""
        return (roll_index + 1 < len(self.rolls) and
                self.rolls[roll_index] + self.rolls[roll_index + 1] == 10)

    def _strike_bonus(self, roll_index: int) -> int:
        """Return the bonus for a strike (next two rolls)."""
        if roll_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[roll_index + 1] + self.rolls[roll_index + 2]

    def _spare_bonus(self, roll_index: int) -> int:
        """Return the bonus for a spare (next single roll)."""
        if roll_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[roll_index + 2]

    def _sum_of_balls_in_frame(self, roll_index: int) -> int:
        """Return the sum of two balls for an open frame."""
        if roll_index + 1 >= len(self.rolls):
            return self.rolls[roll_index] if roll_index < len(self.rolls) else 0
        return self.rolls[roll_index] + self.rolls[roll_index + 1]