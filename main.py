"""Project entry point for the Dynamic Snake Game."""

from snake_game.game import Game


def main() -> None:
    """Launch the playable game loop."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
