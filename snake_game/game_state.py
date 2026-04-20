
"""Game state definitions."""

from enum import Enum


class GameState(str, Enum):
    """All runtime states for the game flow."""

    MENU = "MENU"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    GAME_OVER = "GAME_OVER"
    WIN = "WIN"
    EXIT = "EXIT"
