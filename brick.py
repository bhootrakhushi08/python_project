import pygame, sys

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

ball = pygame.Rect(300, 200, 15, 15)
ball_speed = [3, -3]
paddle = pygame.Rect(250, 350, 100, 10)
bricks = [pygame.Rect(x*60, y*20, 58, 18) for x in range(10) for y in range(5)]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0: paddle.x -= 5
    if keys[pygame.K_RIGHT] and paddle.right < 600: paddle.x += 5

    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    if ball.left <= 0 or ball.right >= 600: ball_speed[0] = -ball_speed[0]
    if ball.top <= 0: ball_speed[1] = -ball_speed[1]
    if ball.colliderect(paddle): ball_speed[1] = -ball_speed[1]

    for brick in bricks[:]:
        if ball.colliderect(brick):
            ball_speed[1] = -ball_speed[1]
            bricks.remove(brick)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), paddle)
    pygame.draw.ellipse(screen, (255, 0, 0), ball)
    for brick in bricks:
        pygame.draw.rect(screen, (0, 255, 0), brick)
    pygame.display.flip()
    clock.tick(60)
