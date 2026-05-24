# Import pygame
import pygame
import random

# Initialize pygame
pygame.init()

# Screen size
WIDTH = 800
HEIGHT = 600

# Create game screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Collision Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Font for score
font = pygame.font.SysFont(None, 40)

# Player sprite
player = pygame.Rect(370, 500, 50, 50)

# Enemy sprites list
enemies = []

# Create 7 enemy sprites
for i in range(7):
    x = random.randint(0, WIDTH - 50)
    y = random.randint(0, 300)
    enemy = pygame.Rect(x, y, 50, 50)
    enemies.append(enemy)

# Score variable
score = 0

# Game loop
running = True

while running:
    screen.fill(WHITE)

    # Quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 5

    if keys[pygame.K_RIGHT]:
        player.x += 5

    if keys[pygame.K_UP]:
        player.y -= 5

    if keys[pygame.K_DOWN]:
        player.y += 5

    # Collision detection
    for enemy in enemies:
        if player.colliderect(enemy):
            score += 1

            # Move enemy to new random position
            enemy.x = random.randint(0, WIDTH - 50)
            enemy.y = random.randint(0, 300)

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    # Display score
    score_text = font.render("Score: " + str(score), True, BLACK)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.update()

# Quit pygame
pygame.quit()