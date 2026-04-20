"""Snake model and movement logic."""

from __future__ import annotations

from dataclasses import dataclass, field

from snake_game.config import INITIAL_DIRECTION, INITIAL_SNAKE_LENGTH
from snake_game.utils import DIRECTION_VECTORS, Position, add_positions, are_opposite_directions


@dataclass(slots=True)
class Snake:
    """Mutable snake entity with movement and growth behavior."""

    body: list[Position]
    direction: str = INITIAL_DIRECTION
    pending_direction: str = INITIAL_DIRECTION
    _growth_pending: int = field(default=0, init=False)

    @classmethod
    def create_default(cls, start: Position) -> "Snake":
        """Create a centered snake with default length."""
        x, y = start
        body = [(x - offset, y) for offset in range(INITIAL_SNAKE_LENGTH)]
        return cls(body=body)

    @property
    def head(self) -> Position:
        return self.body[0]

    def set_direction(self, new_direction: str) -> None:
        """Queue the next direction if it is valid and not a direct reversal."""
        if new_direction not in DIRECTION_VECTORS:
            return
        if are_opposite_directions(self.direction, new_direction):
            return
        self.pending_direction = new_direction

    def move(self) -> None:
        """Advance snake one cell in the active direction."""
        self.direction = self.pending_direction
        vector = DIRECTION_VECTORS[self.direction]
        next_head = add_positions(self.head, vector)
        self.body.insert(0, next_head)

        if self._growth_pending > 0:
            self._growth_pending -= 1
        else:
            self.body.pop()

    def grow(self, amount: int = 1) -> None:
        """Schedule growth across next movement ticks."""
        self._growth_pending += max(0, amount)

    def collides_with_self(self) -> bool:
        """Return True when the head intersects the body."""
        return self.head in self.body[1:]
