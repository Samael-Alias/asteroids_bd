from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

import pygame, random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle (
                 screen,
                 "white",
                 self.position,
                 self.radius,
                 LINE_WIDTH,
        )
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        speed_increase_ratio = 1.2

        log_event("asteroid_split")
        radius_split = self.radius - ASTEROID_MIN_RADIUS
        angle_split = random.uniform(20, 50)
        
        asteroid1 = Asteroid(self.position.x, self.position.y, radius_split)
        direction = self.velocity.rotate(angle_split)
        asteroid1.velocity = direction * speed_increase_ratio

        asteroid2 = Asteroid(self.position.x, self.position.y, radius_split)
        direction = self.velocity.rotate(-angle_split)
        asteroid2.velocity = direction * speed_increase_ratio 
        

    def update(self, dt):
        self.position += self.velocity * dt
