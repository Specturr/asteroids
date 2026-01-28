import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE_SECONDS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return # small asteroid destroyed
        log_event("asteroid_split")
        angle = random.uniform(20, 50) # generate random angle between 20 and 50
        first_vector = self.velocity.rotate(angle) # first new asteroid movement
        second_vector = self.velocity.rotate(-angle) # second new asteroid movement
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        split_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        split_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        split_asteroid1.velocity = first_vector * 1.2
        split_asteroid2.velocity = second_vector * 1.2
        
        
        
        
        
        