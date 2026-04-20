"""Board and grid helpers."""

from __future__ import annotations

from dataclasses import dataclass

from snake_game.config import GRID_HEIGHT, GRID_WIDTH
from snake_game.utils import Position


@dataclass(frozen=True, slots=True)
class Board:
    """Represents the grid boundaries of the game area."""

    width: int = GRID_WIDTH
    height: int = GRID_HEIGHT

    def in_bounds(self, position: Position) -> bool:
        """Return True when the position is inside the board."""
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height

    def iter_positions(self):
        """Yield every cell coordinate on the board."""
        for y in range(self.height):
            for x in range(self.width):
                yield (x, y)

    def empty_positions(self, occupied: set[Position]) -> list[Position]:
        """Return all board cells that are not occupied."""
        return [position for position in self.iter_positions() if position not in occupied]
