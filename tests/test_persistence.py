from uuid import uuid4

from snake_game.config import DATA_DIR
from snake_game.config import DEFAULT_HIGH_SCORE
from snake_game.persistence import load_high_score, save_high_score


def test_load_high_score_returns_default_for_missing_file():
    target = DATA_DIR / f"test_missing_{uuid4().hex}.json"
    try:
        assert load_high_score(target) == DEFAULT_HIGH_SCORE
    finally:
        target.unlink(missing_ok=True)


def test_load_high_score_returns_default_for_invalid_json():
    target = DATA_DIR / f"test_invalid_{uuid4().hex}.json"
    try:
        target.write_text("{not valid json", encoding="utf-8")
        assert load_high_score(target) == DEFAULT_HIGH_SCORE
    finally:
        target.unlink(missing_ok=True)


def test_save_then_load_high_score_round_trip():
    target = DATA_DIR / f"test_roundtrip_{uuid4().hex}.json"
    try:
        save_high_score(123, target)
        assert load_high_score(target) == 123
    finally:
        target.unlink(missing_ok=True)


def test_save_high_score_sanitizes_negative_values():
    target = DATA_DIR / f"test_negative_{uuid4().hex}.json"
    try:
        save_high_score(-50, target)
        assert load_high_score(target) == 0
    finally:
        target.unlink(missing_ok=True)
