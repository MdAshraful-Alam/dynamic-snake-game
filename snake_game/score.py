"""Score and progression logic."""

from __future__ import annotations

from dataclasses import dataclass

from snake_game.config import DEFAULT_HIGH_SCORE, INITIAL_SPEED, MAX_SPEED, SCORE_PER_FOOD, SPEED_INCREASE_FOODS


@dataclass(slots=True)
class Score:
    """Tracks scoring and dynamic speed progression."""

    points: int = 0
    foods_eaten: int = 0
    high_score: int = DEFAULT_HIGH_SCORE

    def on_food_eaten(self) -> None:
        """Update score values when food is consumed."""
        self.foods_eaten += 1
        self.points += SCORE_PER_FOOD
        if self.points > self.high_score:
            self.high_score = self.points

    def current_speed(self) -> int:
        """Compute snake speed from progression settings."""
        increments = self.foods_eaten // SPEED_INCREASE_FOODS
        return min(MAX_SPEED, INITIAL_SPEED + increments)
