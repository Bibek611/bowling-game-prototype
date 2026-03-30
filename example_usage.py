from bowling_game import BowlingGame

def example_game():
    game = BowlingGame()
    # Sequence: Strike, 3,6, Spare(5,5), 8,1, Strike, Strike, Strike, 9,0, Spare(7,3), 10,10,8
    rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
    for pins in rolls:
        game.roll(pins)
    return game.score()