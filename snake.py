import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

snake = [(300, 300)]
dx, dy = CELL, 0
speed = 8

score = 0
level = 1

walls = []
for x in range(0, WIDTH, CELL):
    walls.append((x, 0))
    walls.append((x, HEIGHT - CELL))
for y in range(0, HEIGHT, CELL):
    walls.append((0, y))
    walls.append((WIDTH - CELL, y))

def random_food():
    while True:
        pos = (
            random.randrange(CELL, WIDTH - CELL, CELL),
            random.randrange(CELL, HEIGHT - CELL, CELL)
        )
        if pos not in snake and pos not in walls:
            return pos

food = random_food()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and dx == 0:
                dx, dy = -CELL, 0
            elif event.key == pygame.K_RIGHT and dx == 0:
                dx, dy = CELL, 0
            elif event.key == pygame.K_UP and dy == 0:
                dx, dy = 0, -CELL
            elif event.key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, CELL

    head_x, head_y = snake[0]
    new_head = (head_x + dx, head_y + dy)

    if (
        new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT or
        new_head in walls or
        new_head in snake
    ):
        running = False
        continue

    snake.insert(0, new_head)

    if new_head == food:
        score += 1
        food = random_food()

        level = score // 4 + 1
        speed = 8 + (level - 1) * 2
    else:
        snake.pop()

    screen.fill("black")

    for wall in walls:
        pygame.draw.rect(screen, "gray", (wall[0], wall[1], CELL, CELL))

    for segment in snake:
        pygame.draw.rect(screen, "green", (segment[0], segment[1], CELL, CELL))

    pygame.draw.rect(screen, "red", (food[0], food[1], CELL, CELL))

    score_text = font.render(f"Score: {score}", True, "white")
    level_text = font.render(f"Level: {level}", True, "white")
    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (10, 40))

    pygame.display.flip()
    clock.tick(speed)

pygame.quit()