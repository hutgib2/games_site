import math
from utils.timer import Timer
from game.settings import *
from game.surfs import TOWER_SURFS
from game.bullet import Bullet


# TODO: make different classes for different tower types and upgraded towers
# TODO: make towers rotate to face shoot direction
# TODO: create a menu showing the price of a tower to build and upgrade

class Tower(pygame.sprite.Sprite):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(groups)
        self.pos = pos
        self.enemy_sprites = enemy_sprites
        self.bullet_sprites = bullet_sprites
        self.range = None
        self.damage = None
        self.image = None
        # self.shoot_cooldown = None
        # self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=True, autostart=True)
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
    
    def fire(self):
        target = self.get_target()
        if not target:
            return
        dx = target.pos[0] - self.pos[0]
        dy = target.pos[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        Bullet([self.pos[0], self.pos[1]], [dx / dist, dy / dist], 16, self.damage, self.bullet_sprites)

    def update(self):
        screen.blit(self.image, self.rect)
        pygame.draw.circle(screen, self.radius_color, (self.pos[0], self.pos[1]), self.range, 2)
        self.shoot_timer.update()

class Machinegun_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 8
        self.damage = 1
        self.type = 'base'
        self.image = TOWER_SURFS['mg']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 500
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Machinegun_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 2
        self.type = 'mid'
        self.image = TOWER_SURFS['mg2']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 250
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Machinegun_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 3
        self.type = 'max'
        self.image = TOWER_SURFS['mg3']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 125
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Cannon_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 2
        self.type = 'base'
        self.image = TOWER_SURFS['cannon']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1500
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Cannon_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 3
        self.damage = 4
        self.type = 'mid'
        self.image = TOWER_SURFS['cannon2']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1125
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Cannon_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 2
        self.damage = 6
        self.type = 'max'
        self.image = TOWER_SURFS['cannon3']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 750
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Missilelauncher_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 12
        self.damage = 3
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1200
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Missilelauncher_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 9
        self.damage = 6
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher2']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 700
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

class Missilelauncher_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 9
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher3']
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 400
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)