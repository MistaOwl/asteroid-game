import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)


	def draw(self,screen):
		pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return

		else:
			log_event("asteroid_split")
			angle = random.uniform(20,50)
			velocity_one = self.velocity.rotate(angle)
			velocity_two = self.velocity.rotate(-angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS

			ast_one = Asteroid(self.position.x, self.position.y, new_radius)
			ast_two = Asteroid(self.position.x, self.position.y, new_radius)

			ast_one.velocity = velocity_one * 1.2
			ast_two.velocity = velocity_two * 1.2

			
