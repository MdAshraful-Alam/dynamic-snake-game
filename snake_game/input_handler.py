"""State-aware input handling."""

from __future__ import annotations

import pygame

from snake_game.game_state import GameState


class InputHandler:
    """Translate keyboard events into actions based on current state."""

    def resolve_action(self, key: int, state: GameState) -> str | None:
        """Return action string or None for ignored input."""
        if key == pygame.K_ESCAPE:
            return "QUIT"

        if state == GameState.MENU:
            if key in (pygame.K_RETURN, pygame.K_SPACE):
                return "START"
            return None

        if state == GameState.PLAYING:
            if key == pygame.K_p:
                return "PAUSE"
            if key in (pygame.K_UP, pygame.K_w):
                return "DIR_UP"
            if key in (pygame.K_DOWN, pygame.K_s):
                return "DIR_DOWN"
            if key in (pygame.K_LEFT, pygame.K_a):
                return "DIR_LEFT"
            if key in (pygame.K_RIGHT, pygame.K_d):
                return "DIR_RIGHT"
            return None

        if state == GameState.PAUSED:
            if key == pygame.K_p:
                return "RESUME"
            return None

        if state in (GameState.GAME_OVER, GameState.WIN):
            if key == pygame.K_r:
                return "RESTART"
            return None

        return None
