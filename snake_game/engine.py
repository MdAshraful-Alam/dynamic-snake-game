"""Gameplay update engine."""

from __future__ import annotations

from dataclasses import dataclass

from snake_game.board import Board
from snake_game.food import Food
from snake_game.obstacle import ObstacleField
from snake_game.score import Score
from snake_game.snake import Snake


@dataclass(frozen=True, slots=True)
class TickResult:
    """Results of a single update tick."""

    game_over: bool = False
    ate_food: bool = False
    board_full: bool = False
    hit_obstacle: bool = False


@dataclass(slots=True)
class Engine:
    """Owns game-rule updates for each movement tick."""

    board: Board
    snake: Snake
    food: Food
    score: Score
    obstacles: ObstacleField

    def tick(self) -> TickResult:
        """Advance one tick and resolve collisions and scoring."""
        self.snake.move()

        if not self.board.in_bounds(self.snake.head):
            return TickResult(game_over=True)

        if self.snake.head in self.obstacles.positions:
            return TickResult(game_over=True, hit_obstacle=True)

        if self.snake.collides_with_self():
            return TickResult(game_over=True)

        if self.food.position is not None and self.snake.head == self.food.position:
            self.snake.grow(1)
            self.score.on_food_eaten()
            blocked = set(self.snake.body) | self.obstacles.positions
            spawned = self.food.respawn(self.board, occupied=blocked)
            if not spawned:
                return TickResult(board_full=True)

            if self.obstacles.should_add_obstacle(self.score.foods_eaten):
                blocked_with_food = blocked | ({self.food.position} if self.food.position else set())
                self.obstacles.spawn_one(self.board, blocked=blocked_with_food)

            return TickResult(ate_food=True)

        return TickResult()
