import pygame, sys, calendar, datetime

pygame.init()
screen = pygame.display.set_mode((600, 500))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)

WHITE, BLACK, RED, BLUE = (255,255,255), (0,0,0), (200,0,0), (0,0,200)

# Current date
today = datetime.date.today()
current_year, current_month = today.year, today.month

def draw_calendar(year, month):
    screen.fill(WHITE)

    # Title (Month + Year)
    title = font.render(f"{calendar.month_name[month]} {year}", True, BLACK)
    screen.blit(title, (200, 20))

    # Weekday headers
    days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    for i, d in enumerate(days):
        text = small_font.render(d, True, BLUE)
        screen.blit(text, (50 + i*70, 70))

    # Month grid
    cal = calendar.monthcalendar(year, month)
    for row, week in enumerate(cal):
        for col, day in enumerate(week):
            if day != 0:
                color = RED if (day == today.day and month == today.month and year == today.year) else BLACK
                text = small_font.render(str(day), True, color)
                screen.blit(text, (50 + col*70, 120 + row*60))

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RIGHT:  # Next month
                current_month += 1
                if current_month > 12:
                    current_month = 1
                    current_year += 1
            if e.key == pygame.K_LEFT:   # Previous month
                current_month -= 1
                if current_month < 1:
                    current_month = 12
                    current_year -= 1
            if e.key == pygame.K_UP:     # Next year
                current_year += 1
            if e.key == pygame.K_DOWN:   # Previous year
                current_year -= 1

    draw_calendar(current_year, current_month)
    pygame.display.flip()
    clock.tick(30)
