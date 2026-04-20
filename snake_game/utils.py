"""Shared helpers for grid-based movement and position generation."""

from __future__ import annotations

import random
from typing import Iterable


Position = tuple[int, int]


DIRECTION_VECTORS: dict[str, Position] = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0),
}


def add_positions(a: Position, b: Position) -> Position:
    """Return the vector sum of two grid positions."""
    return a[0] + b[0], a[1] + b[1]


def are_opposite_directions(first: str, second: str) -> bool:
    """True when one direction would reverse directly into the other."""
    if first not in DIRECTION_VECTORS or second not in DIRECTION_VECTORS:
        return False
    dx1, dy1 = DIRECTION_VECTORS[first]
    dx2, dy2 = DIRECTION_VECTORS[second]
    return dx1 == -dx2 and dy1 == -dy2


def choose_random_position(candidates: Iterable[Position], rng: random.Random | None = None) -> Position | None:
    """Choose a random position from an iterable or return None if empty."""
    candidate_list = list(candidates)
    if not candidate_list:
        return None
    random_source = rng or random
    return random_source.choice(candidate_list)
