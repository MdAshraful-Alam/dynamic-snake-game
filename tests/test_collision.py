from snake_game.board import Board
from snake_game.engine import Engine
from snake_game.food import Food
from snake_game.obstacle import ObstacleField
from snake_game.score import Score
from snake_game.snake import Snake


def test_wall_collision_triggers_game_over():
    board = Board(width=5, height=5)
    snake = Snake(body=[(4, 2), (3, 2), (2, 2)], direction="RIGHT", pending_direction="RIGHT")
    engine = Engine(board=board, snake=snake, food=Food(position=(0, 0)), score=Score(), obstacles=ObstacleField())
    result = engine.tick()
    assert result.game_over is True


def test_self_collision_triggers_game_over():
    board = Board(width=6, height=6)
    snake = Snake(
        body=[(2, 2), (2, 1), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (1, 2), (1, 1)],
        direction="LEFT",
        pending_direction="LEFT",
    )
    engine = Engine(board=board, snake=snake, food=Food(position=(0, 0)), score=Score(), obstacles=ObstacleField())
    result = engine.tick()
    assert result.game_over is True
    assert result.hit_obstacle is False


def test_obstacle_collision_triggers_game_over():
    board = Board(width=6, height=6)
    snake = Snake(body=[(2, 2), (1, 2), (0, 2)], direction="RIGHT", pending_direction="RIGHT")
    obstacles = ObstacleField(positions={(3, 2)})
    engine = Engine(board=board, snake=snake, food=Food(position=(0, 0)), score=Score(), obstacles=obstacles)
    result = engine.tick()
    assert result.game_over is True
    assert result.hit_obstacle is True


def test_food_collision_updates_score_and_flags_ate_food():
    board = Board(width=8, height=8)
    snake = Snake(body=[(2, 2), (1, 2), (0, 2)], direction="RIGHT", pending_direction="RIGHT")
    food = Food(position=(3, 2))
    score = Score()
    engine = Engine(board=board, snake=snake, food=food, score=score, obstacles=ObstacleField())
    result = engine.tick()
    assert result.ate_food is True
    assert result.game_over is False
    assert score.points == 10
    assert score.foods_eaten == 1
