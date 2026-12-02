from game.settings import *
from game.surfs import TOWER_SURFS

# TODO: make different classes for different tower types and upgraded towers
# TODO: make towers rotate to face shoot direction
# TODO: move shoot code into this class from td.py
# TODO: create a menu showing the price of a tower to build and upgrade

class Tower(pygame.sprite.Sprite):
    def __init__(self, pos, range, damage, cooldown, fire_rate, groups):
        super().__init__(groups)
        self.pos = pos
        self.range = range
        self.damage = damage
        self.cooldown = cooldown
        self.fire_rate = fire_rate
        self.image = TOWER_SURFS['mg']
        self.rect = self.image.get_frect(center = self.pos)
        self.radius_color = (100, 100, 100)

    def update(self):
        screen.blit(self.image, self.rect)
        pygame.draw.circle(screen, self.radius_color, (self.pos[0], self.pos[1]), self.range, 2)