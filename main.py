# -*- coding: utf-8 -*-
import pygame
import random
import math
import time

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake & Apple Game-Nithin")

clock = pygame.time.Clock()

BG = (25, 35, 25)

SNAKE_GREEN = (45, 150, 55)
SNAKE_DARK = (20, 90, 30)
SNAKE_LIGHT = (100, 190, 90)

APPLE_RED = (220, 35, 35)
APPLE_LIGHT = (255, 150, 150)
LEAF_GREEN = (30, 150, 50)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

BLUE = (45, 120, 220)
BLUE_HOVER = (65, 145, 245)

RED = (255, 80, 80)
GRAY = (180, 180, 180)

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 30)
big_font = pygame.font.Font(None, 70)

SNAKE_SIZE = 20
MAX_CONTINUES = 3


def create_apple():

    while True:

        apple = (
            random.randrange(
                40,
                WIDTH - 40,
                SNAKE_SIZE
            ),
            random.randrange(
                80,
                HEIGHT - 40,
                SNAKE_SIZE
            )
        )

        if apple not in snake:
            return apple


def draw_apple(position):

    x, y = position

    pygame.draw.ellipse(
        screen,
        (80, 20, 20),
        (x - 16, y - 10, 32, 28)
    )

    pygame.draw.circle(
        screen,
        APPLE_RED,
        (x - 7, y),
        14
    )

    pygame.draw.circle(
        screen,
        APPLE_RED,
        (x + 7, y),
        14
    )

    pygame.draw.line(
        screen,
        (90, 50, 20),
        (x, y - 10),
        (x + 2, y - 22),
        4
    )

    pygame.draw.ellipse(
        screen,
        LEAF_GREEN,
        (x + 2, y - 25, 15, 8)
    )

    pygame.draw.circle(
        screen,
        APPLE_LIGHT,
        (x - 9, y - 7),
        4
    )


def draw_snake(snake, direction):

    for index, segment in enumerate(snake):

        x, y = segment

        if index == 0:
            color = SNAKE_DARK
        else:
            color = SNAKE_GREEN

        pygame.draw.circle(
            screen,
            color,
            (x, y),
            12
        )

        if index != 0:

            pygame.draw.circle(
                screen,
                SNAKE_LIGHT,
                (x - 4, y - 4),
                4
            )

        if index == 0:

            pygame.draw.circle(
                screen,
                SNAKE_GREEN,
                (x, y),
                15
            )

            if direction == "RIGHT":

                eyes = [
                    (x + 7, y - 6),
                    (x + 7, y + 6)
                ]

            elif direction == "LEFT":

                eyes = [
                    (x - 7, y - 6),
                    (x - 7, y + 6)
                ]

            elif direction == "UP":

                eyes = [
                    (x - 6, y - 7),
                    (x + 6, y - 7)
                ]

            else:

                eyes = [
                    (x - 6, y + 7),
                    (x + 6, y + 7)
                ]

            for eye in eyes:

                pygame.draw.circle(
                    screen,
                    WHITE,
                    eye,
                    4
                )

                pygame.draw.circle(
                    screen,
                    BLACK,
                    eye,
                    2
                )

            if direction == "RIGHT":

                pygame.draw.line(
                    screen,
                    RED,
                    (x + 13, y),
                    (x + 23, y),
                    2
                )

                pygame.draw.line(
                    screen,
                    RED,
                    (x + 23, y),
                    (x + 27, y - 4),
                    2
                )

                pygame.draw.line(
                    screen,
                    RED,
                    (x + 23, y),
                    (x + 27, y + 4),
                    2
                )

            elif direction == "LEFT":

                pygame.draw.line(
                    screen,
                    RED,
                    (x - 13, y),
                    (x - 23, y),
                    2
                )

                pygame.draw.line(
                    screen,
                    RED,
                    (x - 23, y),
                    (x - 27, y - 4),
                    2
                )

                pygame.draw.line(
                    screen,
                    RED,
                    (x - 23, y),
                    (x - 27, y + 4),
                    2
                )


def reset_game():

    snake = [
        (400, 300),
        (380, 300),
        (360, 300)
    ]

    direction = "RIGHT"

    dx = 20
    dy = 0

    score = 0

    start_time = time.time()

    return (
        snake,
        direction,
        dx,
        dy,
        score,
        start_time
    )


snake, direction, dx, dy, score, start_time = reset_game()

apple = create_apple()

game_over = False
running = True

continue_count = 0

final_time = 0
paused_time = 0


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if not game_over:

                if event.key == pygame.K_LEFT:

                    if dx == 0:

                        dx = -20
                        dy = 0
                        direction = "LEFT"

                elif event.key == pygame.K_RIGHT:

                    if dx == 0:

                        dx = 20
                        dy = 0
                        direction = "RIGHT"

                elif event.key == pygame.K_UP:

                    if dy == 0:

                        dx = 0
                        dy = -20
                        direction = "UP"

                elif event.key == pygame.K_DOWN:

                    if dy == 0:

                        dx = 0
                        dy = 20
                        direction = "DOWN"

            if game_over and event.key == pygame.K_r:

                (
                    snake,
                    direction,
                    dx,
                    dy,
                    score,
                    start_time
                ) = reset_game()

                apple = create_apple()

                continue_count = 0

                final_time = 0
                paused_time = 0

                game_over = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            if game_over:

                if (
                    270 <= mouse_x <= 530
                    and
                    350 <= mouse_y <= 405
                ):

                    if continue_count < MAX_CONTINUES:

                        continue_count += 1

                        snake = [
                            (400, 300),
                            (380, 300),
                            (360, 300)
                        ]

                        dx = 20
                        dy = 0
                        direction = "RIGHT"

                        start_time = (
                            time.time() - paused_time
                        )

                        game_over = False


    if not game_over:

        head_x = snake[0][0] + dx
        head_y = snake[0][1] + dy

        new_head = (
            head_x,
            head_y
        )

        snake.insert(
            0,
            new_head
        )

        distance = math.sqrt(
            (head_x - apple[0]) ** 2
            +
            (head_y - apple[1]) ** 2
        )

        if distance < 22:

            score += 1

            apple = create_apple()

        else:

            snake.pop()

        if (
            head_x < 20
            or
            head_x > WIDTH - 20
            or
            head_y < 60
            or
            head_y > HEIGHT - 20
        ):

            final_time = int(
                time.time() - start_time
            )

            paused_time = final_time

            game_over = True

        if new_head in snake[1:]:

            final_time = int(
                time.time() - start_time
            )

            paused_time = final_time

            game_over = True


    screen.fill(BG)

    for x in range(
        0,
        WIDTH,
        40
    ):

        pygame.draw.line(
            screen,
            (30, 50, 30),
            (x, 50),
            (x, HEIGHT)
        )

    for y in range(
        60,
        HEIGHT,
        40
    ):

        pygame.draw.line(
            screen,
            (30, 50, 30),
            (0, y),
            (WIDTH, y)
        )

    pygame.draw.rect(
        screen,
        (15, 25, 15),
        (0, 0, WIDTH, 50)
    )

    title = font.render(
        "🐍 Snake & Apple",
        True,
        WHITE
    )

    screen.blit(
        title,
        (20, 12)
    )

    if not game_over:

        current_time = int(
            time.time() - start_time
        )

    else:

        current_time = paused_time

    minutes = current_time // 60
    seconds = current_time % 60

    timer_text = font.render(
        f"Time: {minutes:02d}:{seconds:02d}",
        True,
        WHITE
    )

    screen.blit(
        timer_text,
        (350, 12)
    )

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(
        score_text,
        (WIDTH - 150, 12)
    )

    draw_apple(apple)

    draw_snake(
        snake,
        direction
    )


    if game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill(
            (0, 0, 0, 175)
        )

        screen.blit(
            overlay,
            (0, 0)
        )

        game_text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            game_text,
            (
                WIDTH // 2 - 170,
                135
            )
        )

        final_score = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(
            final_score,
            (
                WIDTH // 2 - 70,
                225
            )
        )

        final_timer = font.render(
            f"Time: {minutes:02d}:{seconds:02d}",
            True,
            WHITE
        )

        screen.blit(
            final_timer,
            (
                WIDTH // 2 - 80,
                265
            )
        )

        if continue_count < MAX_CONTINUES:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            if (
                270 <= mouse_x <= 530
                and
                350 <= mouse_y <= 405
            ):

                button_color = BLUE_HOVER

            else:

                button_color = BLUE

            pygame.draw.rect(
                screen,
                button_color,
                (
                    270,
                    350,
                    260,
                    55
                ),
                border_radius=12
            )

            continue_text = font.render(
                "CONTINUE GAME",
                True,
                WHITE
            )

            screen.blit(
                continue_text,
                (
                    310,
                    366
                )
            )

            counter_text = small_font.render(
                f"{MAX_CONTINUES - continue_count} continues remaining",
                True,
                WHITE
            )

            screen.blit(
                counter_text,
                (
                    300,
                    420
                )
            )

        else:

            disabled_text = font.render(
                "NO CONTINUES LEFT",
                True,
                GRAY
            )

            screen.blit(
                disabled_text,
                (
                    300,
                    365
                )
            )

        retry_text = font.render(
            "Press R = New Game",
            True,
            WHITE
        )

        screen.blit(
            retry_text,
            (
                285,
                465
            )
        )

    pygame.display.update()

    clock.tick(10)


pygame.quit()