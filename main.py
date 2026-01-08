import pygame
import sys
from circleshape import CircleShape
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()


	Shot.containers = (drawable, updatable, shots)
	AsteroidField.containers = (updatable)
	Asteroid.containers = (asteroids, updatable, drawable)
	Player.containers = (updatable, drawable)
	player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT / 2)

	asteroid_field = AsteroidField()

	clock = pygame.time.Clock()
	dt = 0

	while True:

		dt = clock.tick(60) / 1000


		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return


		log_state() 

		updatable.update(dt)
		
		for asteroid in asteroids:
			for shot in shots:
				if shot.collides_with(asteroid):
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()


		for asteroid in asteroids:
			if asteroid.collides_with(player):
				log_event("player_hit")
				print("Game Over!")
				sys.exit()

		screen.fill("black")

		for sprite in drawable:
			sprite.draw(screen)

		pygame.display.flip()


if __name__ == "__main__":
    main()
