"""Obstacle management."""

from __future__ import annotations

from dataclasses import dataclass, field
import random

from snake_game.board import Board
from snake_game.config import MAX_OBSTACLES, OBSTACLE_START_FOODS, OBSTACLE_STEP_FOODS
from snake_game.utils import Position, choose_random_position


@dataclass(slots=True)
class ObstacleField:
    """Tracks and spawns obstacle cells."""

    positions: set[Position] = field(default_factory=set)

    def should_add_obstacle(self, foods_eaten: int) -> bool:
        """Return True when progression requires a new obstacle."""
        if foods_eaten < OBSTACLE_START_FOODS:
            return False
        if len(self.positions) >= MAX_OBSTACLES:
            return False
        thresholds_passed = ((foods_eaten - OBSTACLE_START_FOODS) // OBSTACLE_STEP_FOODS) + 1
        return len(self.positions) < thresholds_passed

    def spawn_one(
        self,
        board: Board,
        blocked: set[Position],
        rng: random.Random | None = None,
    ) -> bool:
        """Spawn one obstacle in an empty cell."""
        unavailable = set(blocked) | self.positions
        empty_positions = board.empty_positions(unavailable)
        new_position = choose_random_position(empty_positions, rng=rng)
        if new_position is None:
            return False
        self.positions.add(new_position)
        return True
