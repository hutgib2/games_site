from game.settings import *

class Sprite(pygame.sprite.Sprite):
	def __init__(self, groups):
		super().__init__(groups)

	def draw(self):
		screen.blit(self.image, self.rect)