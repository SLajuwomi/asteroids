import pygame
import sys
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    game_clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    all_asteroids = pygame.sprite.Group()
    all_shots = pygame.sprite.Group()

    Shot.containers = (updatable, drawable, all_shots)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (all_asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        for asteroid in all_asteroids:
            for shot in all_shots:
                if shot.is_colliding(asteroid):
                    shot.kill()
                    asteroid.split()
            if asteroid.is_colliding(player):
                print("Game over!")
                sys.exit()

        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()

        delta_time_ms = game_clock.tick(60)
        dt = delta_time_ms / 1000

if __name__ == "__main__":
    main()
