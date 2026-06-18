import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

snake = [(100, 50), (90, 50), (80, 50)]
direction = (10, 0)
food = (300, 200)

def draw_snake():
    for pos in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*pos, 10, 10))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]: direction = (0, -10)
    if keys[pygame.K_DOWN]: direction = (0, 10)
    if keys[pygame.K_LEFT]: direction = (-10, 0)
    if keys[pygame.K_RIGHT]: direction = (10, 0)

    new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, new_head)

    if new_head == food:
        food = (random.randrange(0, 600, 10), random.randrange(0, 400, 10))
    else:
        snake.pop()

    screen.fill((0, 0, 0))
    draw_snake()
    pygame.draw.rect(screen, (255, 0, 0), (*food, 10, 10))
    pygame.display.flip()
    clock.tick(5)
