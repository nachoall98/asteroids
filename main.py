import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids= pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    Shot.containers = (shots, updatable, drawable)

    Player.containers = (updatable, drawable)

    player = Player(x, y)
    while True:
        updatable.update(dt)
        for asteroid in list(asteroids):
            asteroid_removed = False
            for shot in shots:
                if asteroid.collision(shot):
                    new_asteroids_info = asteroid.split()
                    if new_asteroids_info is not None:
                         asteroid1, asteroid2 = new_asteroids_info
                         asteroids.add(asteroid1)
                         asteroids.add(asteroid2)
                    shot.kill()
                    asteroids.remove(asteroid)
                    asteroid_removed = True
                    break
            if asteroid_removed == True:
                continue
            if asteroid.collision(player):
                print("Game over!")
                sys.exit()
        screen.fill("black")
        for drawing in drawable:
            drawing.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
