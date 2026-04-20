"""Food spawning logic."""

from __future__ import annotations

from dataclasses import dataclass
import random

from snake_game.board import Board
from snake_game.utils import Position, choose_random_position


@dataclass(slots=True)
class Food:
    """Represents a single food item on the board."""

    position: Position | None = None

    def respawn(
        self,
        board: Board,
        occupied: set[Position],
        rng: random.Random | None = None,
    ) -> bool:
        """Spawn food in an empty cell. Returns False when no cell is available."""
        empty_cells = board.empty_positions(occupied)
        choice = choose_random_position(empty_cells, rng=rng)
        self.position = choice
        return choice is not None
