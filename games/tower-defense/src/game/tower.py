import math
from game.settings import *
from game.surfs import TOWER_SURFS
from game.bullet import Bullet


# TODO: make different classes for different tower types and upgraded towers
# TODO: make towers rotate to face shoot direction
# TODO: create a menu showing the price of a tower to build and upgrade


# TODO: move shoot code into this class from td.py
# Task: Move shoot code into this class
# copy over the code for shooting from td.py
# add any missing vars from td via the args
# rename any to match local context

class Tower(pygame.sprite.Sprite):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(groups)
        self.pos = pos
        self.enemy_sprites = enemy_sprites
        self.bullet_sprites = bullet_sprites
        self.range = WINDOW_WIDTH / 4
        self.damage = 1
        self.cooldown = 0
        self.fire_rate = 16
        self.image = TOWER_SURFS['mg']
        self.rect = self.image.get_frect(center = self.pos)
        self.radius_color = (100, 100, 100)

    def get_target(self):
        furthest = None
        furthest_dist = -1
        for enemy in self.enemy_sprites:
            dist = math.hypot(enemy.pos[0] - self.pos[0], enemy.pos[1] - self.pos[1])
            if dist < self.range and enemy.target > furthest_dist:
                furthest = enemy
                furthest_dist = enemy.target
        return furthest
    
    def fire(self, target):
        dx = target.pos[0] - self.pos[0]
        dy = target.pos[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        Bullet([self.pos[0], self.pos[1]], [dx / dist, dy / dist], 16, self.damage, self.bullet_sprites)
        self.cooldown = self.fire_rate

    def update(self):
        screen.blit(self.image, self.rect)
        pygame.draw.circle(screen, self.radius_color, (self.pos[0], self.pos[1]), self.range, 2)
        if self.cooldown > 0:
            self.cooldown -= 1
            return
        target = self.get_target()
        if target:
            self.fire(target)


# class Mg(Tower):
#     def __init__(self, groups):
#         super().__init__(groups)
#         self.range = 64
#         self.damage = 1
#         self.cooldown = 0.2
#         self.fire_rate = 