from circleshape import *
from constants import *
from logger import log_event
import random
from player import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        WHITE = (255, 255, 255)
        pygame.draw.circle(screen, WHITE, self.position, self.radius,LINE_WIDTH)


    def update(self, dt):
        self.position+=(self.velocity * dt)
    
    
    def split(self):
        #1
        self.kill()
        #2
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        
        random_angle=random.uniform(20,50)
        #3,4
        first_new_asteroids_movement= self.velocity.rotate(random_angle)
        second_new_asteroids_movement= self.velocity.rotate(-(random_angle))

        # 5
        new_radius=self.radius-ASTEROID_MIN_RADIUS

        #6
        ast1=Asteroid(self.position.x, self.position.y, new_radius)
        ast2=Asteroid(self.position.x, self.position.y, new_radius)

        #7
        ast1.velocity = first_new_asteroids_movement * 1.2
        ast2.velocity = second_new_asteroids_movement * 1.2


        



    

    