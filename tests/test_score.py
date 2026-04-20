from snake_game.config import INITIAL_SPEED, MAX_SPEED, SCORE_PER_FOOD, SPEED_INCREASE_FOODS
from snake_game.score import Score


def test_score_increments_on_food():
    score = Score()
    score.on_food_eaten()
    assert score.points == SCORE_PER_FOOD
    assert score.foods_eaten == 1


def test_high_score_updates_when_points_exceed_previous():
    score = Score(high_score=5)
    score.on_food_eaten()
    assert score.points == SCORE_PER_FOOD
    assert score.high_score == SCORE_PER_FOOD


def test_speed_progression_and_cap():
    score = Score()
    for _ in range(SPEED_INCREASE_FOODS * 50):
        score.on_food_eaten()
    assert score.current_speed() <= MAX_SPEED
    assert score.current_speed() == MAX_SPEED
    assert INITIAL_SPEED <= score.current_speed()
