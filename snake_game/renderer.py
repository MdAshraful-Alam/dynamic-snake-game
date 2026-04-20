"""Rendering logic for gameplay and state screens."""

from __future__ import annotations

import pygame

from snake_game.board import Board
from snake_game.config import (
    ACCENT_COLOR,
    BACKGROUND_COLOR,
    CELL_SIZE,
    FOOD_COLOR,
    GRID_COLOR,
    HUD_FONT_SIZE,
    MENU_FONT_SIZE,
    OVERLAY_FONT_SIZE,
    OBSTACLE_COLOR,
    SNAKE_BODY_COLOR,
    SNAKE_HEAD_COLOR,
    TEXT_COLOR,
    TITLE_FONT_SIZE,
)
from snake_game.food import Food
from snake_game.game_state import GameState
from snake_game.obstacle import ObstacleField
from snake_game.score import Score
from snake_game.snake import Snake


class Renderer:
    """Draws game entities and overlays."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.hud_font = pygame.font.SysFont(None, HUD_FONT_SIZE)
        self.overlay_font = pygame.font.SysFont(None, OVERLAY_FONT_SIZE)
        self.menu_font = pygame.font.SysFont(None, MENU_FONT_SIZE)
        self.title_font = pygame.font.SysFont(None, TITLE_FONT_SIZE)

    def render(
        self,
        state: GameState,
        board: Board,
        snake: Snake,
        food: Food,
        obstacles: ObstacleField,
        score: Score,
    ) -> None:
        self.screen.fill(BACKGROUND_COLOR)
        if state == GameState.MENU:
            self._draw_menu(score.high_score)
        else:
            self._draw_grid(board)
            self._draw_obstacles(obstacles)
            self._draw_food(food)
            self._draw_snake(snake)
            self._draw_hud(score)
            if state == GameState.PAUSED:
                self._draw_overlay("Paused - Press P to Resume")
            elif state == GameState.GAME_OVER:
                self._draw_overlay("Game Over - R: Restart, ESC: Exit")
            elif state == GameState.WIN:
                self._draw_overlay("You Win - Board Full - R: Restart")
        pygame.display.flip()

    def _draw_grid(self, board: Board) -> None:
        for x in range(board.width + 1):
            pygame.draw.line(
                self.screen,
                GRID_COLOR,
                (x * CELL_SIZE, 0),
                (x * CELL_SIZE, board.height * CELL_SIZE),
                1,
            )
        for y in range(board.height + 1):
            pygame.draw.line(
                self.screen,
                GRID_COLOR,
                (0, y * CELL_SIZE),
                (board.width * CELL_SIZE, y * CELL_SIZE),
                1,
            )

    def _draw_snake(self, snake: Snake) -> None:
        for index, (x, y) in enumerate(snake.body):
            color = SNAKE_HEAD_COLOR if index == 0 else SNAKE_BODY_COLOR
            pygame.draw.rect(
                self.screen,
                color,
                pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
            )

    def _draw_food(self, food: Food) -> None:
        if food.position is None:
            return
        x, y = food.position
        pygame.draw.rect(
            self.screen,
            FOOD_COLOR,
            pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
        )

    def _draw_obstacles(self, obstacles: ObstacleField) -> None:
        for x, y in obstacles.positions:
            pygame.draw.rect(
                self.screen,
                OBSTACLE_COLOR,
                pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
            )

    def _draw_hud(self, score: Score) -> None:
        hud_text = f"Score: {score.points}   High: {score.high_score}   Speed: {score.current_speed()}"
        surface = self.hud_font.render(hud_text, True, TEXT_COLOR)
        self.screen.blit(surface, (10, 8))

    def _draw_overlay(self, message: str) -> None:
        text_surface = self.overlay_font.render(message, True, ACCENT_COLOR)
        text_rect = text_surface.get_rect(center=self.screen.get_rect().center)
        self.screen.blit(text_surface, text_rect)

    def _draw_menu(self, high_score: int) -> None:
        rect = self.screen.get_rect()
        title = self.title_font.render("Dynamic Snake Game", True, ACCENT_COLOR)
        line_1 = self.menu_font.render("Press ENTER to Start", True, TEXT_COLOR)
        line_2 = self.menu_font.render("Controls: Arrows/WASD, P Pause, ESC Exit", True, TEXT_COLOR)
        line_3 = self.menu_font.render(f"High Score: {high_score}", True, TEXT_COLOR)

        self.screen.blit(title, title.get_rect(center=(rect.centerx, rect.centery - 90)))
        self.screen.blit(line_1, line_1.get_rect(center=(rect.centerx, rect.centery - 20)))
        self.screen.blit(line_2, line_2.get_rect(center=(rect.centerx, rect.centery + 20)))
        self.screen.blit(line_3, line_3.get_rect(center=(rect.centerx, rect.centery + 60)))
