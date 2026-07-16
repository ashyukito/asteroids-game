import pygame
import sys
from constants import SCREEN_HEIGHT
from constants import SCREEN_WIDTH
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

#TODO: Add life display in right corner
#TODO: Add score (asteroids destroyed/time alive)
#TODO: Add item drops (extra life)
#TODO: Add game over screen with final score
#TODO: Add final leaderboard saved to log (?)

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    field = AsteroidField()
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    while True:
            log_state()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
            updatable.update(dt)

            for asteroid in asteroids:
                for shot in shots:
                     if asteroid.collides_with(shot):
                          log_event("asteroid_shot")
                          asteroid.split()
                          shot.kill()
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    if player.lives <= 0:
                        print("Game over!")
                        sys.exit()
                    player.take_damage()
                    print(f"{player.lives} left.")

            screen.fill("black")
            for drawing in drawable:
                drawing.draw(screen)
            pygame.display.flip()
            dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
