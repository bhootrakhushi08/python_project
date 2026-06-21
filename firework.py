import pygame, sys, random, math

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

class Particle:
    def __init__(self, x, y, color, vel, life):
        self.x = x
        self.y = y
        self.color = color
        self.vel = vel
        self.life = life

    def update(self):
        self.x += self.vel[0]
        self.y += self.vel[1]
        self.vel[1] += 0.05  # gravity
        self.life -= 1

    def draw(self, surface):
        if self.life > 0:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 3)

def create_firework():
    x = random.randint(100, 700)
    y = 600
    vel = [0, -random.uniform(4, 7)]
    return Particle(x, y, (255, 255, 255), vel, 60)

fireworks = []

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Launch new fireworks
    if random.randint(1, 30) == 1:
        fireworks.append(create_firework())

    # Update particles
    new_particles = []
    for f in fireworks[:]:
        f.update()
        if f.life <= 0:
            fireworks.remove(f)
            # Explosion
            for _ in range(50):
                angle = random.uniform(0, 2*math.pi)
                speed = random.uniform(1, 4)
                vel = [math.cos(angle)*speed, math.sin(angle)*speed]
                color = random.choice([(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)])
                new_particles.append(Particle(f.x, f.y, color, vel, random.randint(30,60)))
    fireworks.extend(new_particles)

    # Draw
    screen.fill((0,0,0))
    for f in fireworks:
        f.draw(screen)
    pygame.display.flip()
    clock.tick(60)
s
