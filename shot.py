from circleshape import *
from constants import *


class Shot(CircleShape):

    def __init__(self,x,y,radius):
        super().__init__(x, y, radius)

    def draw(self,screen):
        WHITE = (255, 255, 255)
        pygame.draw.circle(screen, WHITE, self.position, self.radius,LINE_WIDTH)
    
    def update(self, dt):
        self.position+=(self.velocity*dt)
        

        