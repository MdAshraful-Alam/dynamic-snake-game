"""Main game controller for full Phase 3 flow."""

from __future__ import annotations

import pygame

from snake_game.board import Board
from snake_game.config import FPS, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from snake_game.engine import Engine
from snake_game.food import Food
from snake_game.game_state import GameState
from snake_game.input_handler import InputHandler
from snake_game.obstacle import ObstacleField
from snake_game.persistence import load_high_score, save_high_score
from snake_game.renderer import Renderer
from snake_game.score import Score
from snake_game.snake import Snake


class Game:
    """Coordinates input, updates, states, and rendering."""

    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock = pygame.time.Clock()
        self.input_handler = InputHandler()
        self.state = GameState.MENU
        self.running = True
        self.high_score = load_high_score()

        self.renderer = Renderer(self.screen)
        self._reset_round()

    def run(self) -> None:
        """Run loop with menu, pause, game-over, and restart states."""
        accumulator = 0.0

        try:
            while self.running:
                delta = self.clock.tick(FPS) / 1000.0
                accumulator += delta

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self._request_exit()
                    elif event.type == pygame.KEYDOWN:
                        action = self.input_handler.resolve_action(event.key, self.state)
                        self._apply_action(action)

                if self.state == GameState.PLAYING:
                    step_interval = 1.0 / self.score.current_speed()
                    while accumulator >= step_interval:
                        accumulator -= step_interval
                        result = self.engine.tick()
                        if result.game_over:
                            self.state = GameState.GAME_OVER
                            self._persist_high_score()
                            break
                        if result.board_full:
                            self.state = GameState.WIN
                            self._persist_high_score()
                            break

                self.renderer.render(
                    state=self.state,
                    board=self.board,
                    snake=self.snake,
                    food=self.food,
                    obstacles=self.obstacles,
                    score=self.score,
                )
        finally:
            pygame.quit()

    def _apply_action(self, action: str | None) -> None:
        """Update game state based on resolved input action."""
        if action is None:
            return

        if action == "QUIT":
            self._request_exit()
        elif action == "START" and self.state == GameState.MENU:
            self.state = GameState.PLAYING
        elif action == "PAUSE" and self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
        elif action == "RESUME" and self.state == GameState.PAUSED:
            self.state = GameState.PLAYING
        elif action == "RESTART" and self.state in (GameState.GAME_OVER, GameState.WIN):
            self._reset_round()
            self.state = GameState.PLAYING
        elif action == "DIR_UP" and self.state == GameState.PLAYING:
            self.snake.set_direction("UP")
        elif action == "DIR_DOWN" and self.state == GameState.PLAYING:
            self.snake.set_direction("DOWN")
        elif action == "DIR_LEFT" and self.state == GameState.PLAYING:
            self.snake.set_direction("LEFT")
        elif action == "DIR_RIGHT" and self.state == GameState.PLAYING:
            self.snake.set_direction("RIGHT")

    def _reset_round(self) -> None:
        """Recreate round-specific entities for a fresh game."""
        self.board = Board()
        start = (self.board.width // 2, self.board.height // 2)
        self.snake = Snake.create_default(start)
        self.food = Food()
        self.obstacles = ObstacleField()
        self.score = Score(high_score=self.high_score)
        self.food.respawn(self.board, occupied=set(self.snake.body))
        self.engine = Engine(
            board=self.board,
            snake=self.snake,
            food=self.food,
            score=self.score,
            obstacles=self.obstacles,
        )

    def _persist_high_score(self) -> None:
        """Save high score if improved during current round."""
        if self.score.high_score > self.high_score:
            self.high_score = self.score.high_score
            save_high_score(self.high_score)

    def _request_exit(self) -> None:
        """Stop main loop after persisting score state."""
        self._persist_high_score()
        self.state = GameState.EXIT
        self.running = False
