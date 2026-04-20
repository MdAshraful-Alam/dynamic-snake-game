import random

from snake_game.board import Board
from snake_game.food import Food


def test_food_respawn_uses_only_empty_cells():
    board = Board(width=4, height=4)
    occupied = {(0, 0), (1, 1), (2, 2), (3, 3)}
    food = Food()
    spawned = food.respawn(board, occupied=occupied, rng=random.Random(7))
    assert spawned is True
    assert food.position is not None
    assert food.position not in occupied
    assert board.in_bounds(food.position)


def test_food_respawn_returns_false_when_board_is_full():
    board = Board(width=2, height=2)
    occupied = {(0, 0), (0, 1), (1, 0), (1, 1)}
    food = Food()
    spawned = food.respawn(board, occupied=occupied, rng=random.Random(2))
    assert spawned is False
    assert food.position is None
