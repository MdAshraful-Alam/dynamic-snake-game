"""Persistence utilities for local high-score storage."""

from __future__ import annotations

import json
from pathlib import Path

from snake_game.config import DEFAULT_HIGH_SCORE, HIGH_SCORE_FILE


def load_high_score(path: Path = HIGH_SCORE_FILE) -> int:
    """Load high score with a safe fallback."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return DEFAULT_HIGH_SCORE
    value = data.get("high_score", DEFAULT_HIGH_SCORE)
    if isinstance(value, int) and value >= 0:
        return value
    return DEFAULT_HIGH_SCORE


def save_high_score(high_score: int, path: Path = HIGH_SCORE_FILE) -> None:
    """Persist high score and create parent directories when needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"high_score": max(0, int(high_score))}
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
