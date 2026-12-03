import pygame

import the_snake


def test_snake_wraps_at_the_right_edge(snake):
    """Verify that the snake reappears at the opposite edge."""
    snake.positions = [(the_snake.SCREEN_WIDTH - the_snake.GRID_SIZE, 100)]
    snake.position = snake.positions[0]
    snake.move()

    assert snake.get_head_position() == (0, 100)


def test_snake_grows_without_removing_its_tail(snake):
    """Verify that a growth step retains the previous tail segment."""
    snake.length = 2
    snake.positions = [(100, 100)]
    snake.position = snake.positions[0]
    snake.move()

    assert snake.positions == [(120, 100), (100, 100)]


def test_reset_restores_initial_state(snake):
    """Verify that reset restores all movement and body state."""
    snake.length = 3
    snake.positions = [(100, 100), (80, 100), (60, 100)]
    snake.direction = the_snake.UP
    snake.next_direction = the_snake.LEFT
    snake.reset()

    assert snake.length == 1
    assert snake.positions == [(the_snake.SCREEN_WIDTH // 2,
                                the_snake.SCREEN_HEIGHT // 2)]
    assert snake.direction == the_snake.RIGHT
    assert snake.next_direction is None


def test_handle_keys_prevents_reversing_direction(snake, monkeypatch):
    """Verify that a key event cannot reverse the current direction."""
    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT)
    monkeypatch.setattr(the_snake.pygame.event, 'get', lambda: [event])

    the_snake.handle_keys(snake)

    assert snake.next_direction is None
