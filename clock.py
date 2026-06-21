import pygame, sys, math, time

pygame.init()
screen = pygame.display.set_mode((400, 400))
clock = pygame.time.Clock()

center = (200, 200)
radius = 150
font = pygame.font.SysFont(None, 40)

def draw_hand(angle, length, color, thickness=4):
    x = center[0] + length * math.cos(angle)
    y = center[1] + length * math.sin(angle)
    pygame.draw.line(screen, color, center, (x, y), thickness)

def draw_numbers():
    for num in range(1, 13):
        angle = math.radians(num * 30 - 90)  # 30° per number
        x = center[0] + (radius - 30) * math.cos(angle)
        y = center[1] + (radius - 30) * math.sin(angle)
        text = font.render(str(num), True, (0, 0, 0))
        rect = text.get_rect(center=(x, y))
        screen.blit(text, rect)

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Get current time
    t = time.localtime()
    sec = t.tm_sec
    minute = t.tm_min
    hour = t.tm_hour % 12

    # Angles (convert to radians, rotate -90° so 12 is at top)
    sec_angle = math.radians(sec * 6 - 90)
    min_angle = math.radians(minute * 6 - 90)
    hour_angle = math.radians(hour * 30 + minute * 0.5 - 90)

    # Draw clock face
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 0), center, radius, 3)

    # Draw numbers 1–12
    draw_numbers()

    # Draw hands
    draw_hand(hour_angle, 70, (0, 0, 0), 6)
    draw_hand(min_angle, 100, (0, 0, 255), 4)
    draw_hand(sec_angle, 120, (255, 0, 0), 2)

    # Digital time display
    time_text = font.render(time.strftime("%H:%M:%S"), True, (0, 0, 0))
    screen.blit(time_text, (140, 350))

    pygame.display.flip()
    clock.tick(60)
