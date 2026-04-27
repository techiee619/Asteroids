from circleshape import  *
from constants import *
from shot import *

class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer=0
    
    def triangle(self):
        foward= pygame.Vector2(0,1).rotate(self.rotation)
        right = pygame.Vector2(0,1).rotate(self.rotation + 90)
        a= self.position + foward * self.radius
        b= self.position - foward * self.radius - right
        c= self.position - foward * self.radius + right
        return [a, b, c]
        
    
    
    def draw(self, screen):
        WHITE = (255, 255, 255)
        # super().draw(screen)
        pygame.draw.polygon(screen,WHITE,self.triangle(), LINE_WIDTH)


    def rotate(self,dt):
        self.rotation += (PLAYER_TURN_SPEED * dt)


    def update(self, dt):
        self.shot_cooldown_timer-=dt
        keys = pygame.key.get_pressed()


        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-dt)
        
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown_timer > 0:
                return "Shooting not allowed"
            elif self.shot_cooldown_timer < 0:
                self.shoot()
                self.shot_cooldown_timer=PLAYER_SHOOT_COOLDOWN_SECONDS
                
        

        
    
    def move(self,dt):
        unit_vector=pygame.Vector2(0,1)
        rotated_vector=unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * (PLAYER_SPEED*dt)
        self.position+=rotated_with_speed_vector


    def shoot(self):
        self.curr_shot=Shot(self.position.x, self.position.y, PLAYER_RADIUS)
        self.curr_shot.velocity = pygame.Vector2(0,1)
        self.curr_shot.velocity = pygame.math.Vector2.rotate(self.curr_shot.velocity, self.rotation)
        self.curr_shot.velocity *= PLAYER_SHOOT_SPEED
        

    

        


        
