import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

# Snake setup
snake = [(100, 50), (90, 50), (80, 50)]
direction = (10, 0)
food = (300, 200)
score = 0
level = 1
speed = 10

def draw_snake():
    for pos in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*pos, 10, 10))

def draw_food():
    pygame.draw.rect(screen, (255, 0, 0), (*food, 10, 10))

def show_score_level():
    text = font.render(f"Score: {score}  Level: {level}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and direction != (0, 10): direction = (0, -10)
    if keys[pygame.K_DOWN] and direction != (0, -10): direction = (0, 10)
    if keys[pygame.K_LEFT] and direction != (10, 0): direction = (-10, 0)
    if keys[pygame.K_RIGHT] and direction != (-10, 0): direction = (10, 0)

    # Move snake
    new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    # Wrap-around edges (Nokia style)
    new_head = (new_head[0] % 600, new_head[1] % 400)

    snake.insert(0, new_head)

    # Eating food
    if new_head == food:
        score += 1
        food = (random.randrange(0, 600, 10), random.randrange(0, 400, 10))
        # Increase level every 5 points
        if score % 5 == 0:
            level += 1
            speed += 2
    else:
        snake.pop()

    # Collision with itself
    if new_head in snake[1:]:
        pygame.quit(); sys.exit()

    # Drawing
    screen.fill((0, 0, 0))
    draw_snake()
    draw_food()
    show_score_level()
    pygame.display.flip()
    clock.tick(speed)
