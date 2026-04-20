from snake_game.snake import Snake


def test_create_default_has_expected_length_and_head():
    snake = Snake.create_default((10, 10))
    assert len(snake.body) == 3
    assert snake.head == (10, 10)


def test_move_updates_head_position():
    snake = Snake(body=[(2, 2), (1, 2), (0, 2)], direction="RIGHT", pending_direction="RIGHT")
    snake.move()
    assert snake.head == (3, 2)
    assert snake.body == [(3, 2), (2, 2), (1, 2)]


def test_reverse_direction_is_blocked():
    snake = Snake(body=[(2, 2), (1, 2), (0, 2)], direction="RIGHT", pending_direction="RIGHT")
    snake.set_direction("LEFT")
    snake.move()
    assert snake.direction == "RIGHT"
    assert snake.head == (3, 2)


def test_grow_increases_length_on_next_move():
    snake = Snake(body=[(2, 2), (1, 2), (0, 2)], direction="RIGHT", pending_direction="RIGHT")
    snake.grow(1)
    snake.move()
    assert len(snake.body) == 4
    assert snake.body == [(3, 2), (2, 2), (1, 2), (0, 2)]


def test_collides_with_self_when_head_overlaps_body():
    snake = Snake(
        body=[(2, 2), (2, 1), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (1, 2), (1, 1)],
        direction="LEFT",
        pending_direction="LEFT",
    )
    snake.move()
    assert snake.collides_with_self() is True
