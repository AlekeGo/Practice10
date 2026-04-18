import pygame
import random
import sys
import time

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")
clock = pygame.time.Clock()
FPS = 60

font_big = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)

SPEED = 5
SCORE = 0
COINS = 0

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 1000)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 60))
        self.image.fill("blue")
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.move_ip(-self.speed, 0)
        if keys[pygame.K_RIGHT]:
            self.rect.move_ip(self.speed, 0)

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 60))
        self.image.fill("red")
        self.rect = self.image.get_rect()
        self._reset()

    def _reset(self):
        global SCORE
        SCORE += 1
        self.rect.left = random.randint(0, WIDTH - self.rect.width)
        self.rect.bottom = 0

    def update(self):
        self.rect.move_ip(0, SPEED)
        if self.rect.top > HEIGHT:
            self._reset()


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill("yellow")
        self.rect = self.image.get_rect()
        self._reset()

    def _reset(self):
        self.rect.left = random.randint(0, WIDTH - self.rect.width)
        self.rect.bottom = random.randint(-600, -50)

    def update(self):
        self.rect.move_ip(0, SPEED)
        if self.rect.top > HEIGHT:
            self._reset()


player = Player()
enemy1 = Enemy()
enemy2 = Enemy()
enemy2.rect.bottom = -HEIGHT // 2

coin1 = Coin()
coin2 = Coin()

all_sprites = pygame.sprite.Group(player, enemy1, enemy2, coin1, coin2)
enemy_sprites = pygame.sprite.Group(enemy1, enemy2)
coin_sprites = pygame.sprite.Group(coin1, coin2)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == INC_SPEED:
            SPEED += 0.5

    all_sprites.update()

    collected_coins = pygame.sprite.spritecollide(player, coin_sprites, False)
    for coin in collected_coins:
        COINS += 1
        coin._reset()

    screen.fill("black")
    all_sprites.draw(screen)

    score_text = font_small.render(
        f"Score: {int(SCORE)}   Speed: {SPEED:.1f}", True, "white"
    )
    coin_text = font_small.render(f"Coins: {COINS}", True, "white")

    screen.blit(score_text, (10, 10))
    screen.blit(coin_text, (WIDTH - 90, 10))

    if pygame.sprite.spritecollideany(player, enemy_sprites):
        time.sleep(1)

        screen.fill("red")
        go_text = font_big.render("Game Over", True, "black")
        score_final = font_small.render(
            f"Final score: {int(SCORE)}   Coins: {COINS}", True, "black"
        )

        screen.blit(go_text, (50, 250))
        screen.blit(score_final, (55, 320))

        pygame.display.flip()
        time.sleep(3)
        pygame.quit()
        sys.exit()

    pygame.display.flip()
    clock.tick(FPS)