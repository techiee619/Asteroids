import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import *
from logger import log_state
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot
from circleshape import CircleShape
import sys




def main():
    print("Starting Asteroids with pygame version:",pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:" ,SCREEN_HEIGHT)
    pygame.init()
    clock=pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable= pygame.sprite.Group()
    drawable= pygame.sprite.Group()
    asteroids= pygame.sprite.Group()
    shots=pygame.sprite.Group()

    Asteroid.containers = (asteroids,updatable,drawable)
    # Asteroid_Field = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Shot.containers= (shots, drawable, updatable)
    Player.containers = (updatable, drawable)
    asteroid_obj=AsteroidField()
    player= Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    
    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        # player hit by asteroid
        for a in asteroids:
            if player.collides_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # disappear on collision
        for ast in asteroids:
            for s in shots:
                if s.collides_with(ast):
                    log_event("asteroid_shot")
                    # pygame.sprite.Sprite.kill(ast)
                    Asteroid.split(ast)
                    pygame.sprite.Sprite.kill(s)
    

        screen.fill("black")
        # player.draw(screen)
        for thing in drawable:
            thing.draw(screen)

        pygame.display.flip()
        mili_to_sec=clock.tick(60)
        dt = mili_to_sec /1000
        # print(dt)


    

if __name__ == "__main__":
    main()

