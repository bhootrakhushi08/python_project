import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((400, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Player car
car = pygame.Rect(180, 500, 40, 80)

# Enemy cars
obstacles = []
score = 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car.left > 0:
        car.x -= 5
    if keys[pygame.K_RIGHT] and car.right < 400:
        car.x += 5

    # Spawn enemy cars
    if random.randint(1, 30) == 1:
        obstacles.append(pygame.Rect(random.randint(0, 360), -80, 40, 80))

    # Move obstacles
    for obs in obstacles[:]:
        obs.y += 5
        if obs.top > 600:
            obstacles.remove(obs)
            score += 1  # survived one car
        if car.colliderect(obs):
            print("Game Over! Final Score:", score)
            pygame.quit(); sys.exit()

    # Drawing section
    screen.fill((50, 50, 50))  # road background
    pygame.draw.rect(screen, (0, 0, 255), car)  # player car
    for obs in obstacles:
        pygame.draw.rect(screen, (255, 0, 0), obs)  # enemy cars

    # Score display
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)
