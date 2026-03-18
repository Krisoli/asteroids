import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        # 1. Fjern den nåværende asteroiden
        self.kill()

        # 2. Hvis den er liten, stopper vi her (ingen splitting)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3. Logg splittingen for testverktøyet
        log_event("asteroid_split")

        # 4. Beregn vinkler og nye hastigheter
        random_angle = random.uniform(20, 50)
        new_vel_1 = self.velocity.rotate(random_angle)
        new_vel_2 = self.velocity.rotate(-random_angle)

        # 5. Ny radius for de mindre bitene
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 6. Lag to nye asteroider (de legges automatisk i grupper via containers)
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = new_vel_1 * 1.2

        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = new_vel_2 * 1.2
