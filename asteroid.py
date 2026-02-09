from operator import ne
from hashlib import new
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
from logger import log_state, log_event
import random
import pygame
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS >= self.radius:
            return
        log_event("asteroid_split")
        direction = random.uniform(20,50)
        newdir1 = self.velocity.rotate(direction) * 1.2
        newdir2 = self.velocity.rotate(-direction) * 1.2
        newradius = self.radius - ASTEROID_MIN_RADIUS
        newasteroid1 = Asteroid(self.position.x, self.position.y, newradius)
        newasteroid2 = Asteroid(self.position.x, self.position.y, newradius)
        newasteroid1.velocity = newdir1
        newasteroid2.velocity = newdir2
