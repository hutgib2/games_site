from game.settings import *

class Sprite(pygame.sprite.Sprite):
	def __init__(self, groups):
		super().__init__(groups)

	def draw(self):
		screen.blit(self.image, self.rect)

class CollisionSprite(pygame.sprite.Sprite):
    def __init__(self, pos, surf, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(topleft = pos)

class Point(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.rect = pygame.Rect(pos, (1, 1))