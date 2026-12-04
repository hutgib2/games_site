from math import atan2, degrees, hypot
from utils.timer import Timer
from game.settings import *
from game.surfs import TOWER_SURFS
from game.bullet import Mg_bullet, Cannon_bullet, Missile

# TODO: create a menu showing the price of a tower to build and upgrade

class Tower(pygame.sprite.Sprite):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(groups)
        self.pos = pos
        self.enemy_sprites = enemy_sprites
        self.bullet_sprites = bullet_sprites
        self.stand_surf = TOWER_SURFS['stand']
        self.stand_rect = self.stand_surf.get_frect(center = self.pos)
        self.image = None
        self.current_image = None
        self.target = None
        self.radius_color = (100, 100, 100)
        self.shoot_timer = None

    def get_direction(self):
        self.target = self.get_target()
        if not self.target:
            return

        target_vec = pygame.Vector2(self.target.pos)
        tower_pos = pygame.Vector2(self.pos)
        if target_vec - tower_pos != 0:
            self.direction = (target_vec - tower_pos).normalize()
        else:
            self.direction = 0

    def rotate(self):
        if not self.target:
            return
        angle = degrees(atan2(-self.direction.y, self.direction.x)) - 90
        self.image = pygame.transform.rotozoom(self.current_image, angle, 1)
        self.rect = self.image.get_frect(center = self.pos)

    def get_target(self):
        furthest = None
        furthest_dist = -1
        for enemy in self.enemy_sprites:
            dist = hypot(enemy.pos[0] - self.pos[0], enemy.pos[1] - self.pos[1])
            if dist < self.range and enemy.target > furthest_dist:
                furthest = enemy
                furthest_dist = enemy.target
        return furthest
    
    def fire(self):
        if not self.target:
            return
        dx = self.target.pos[0] - self.pos[0]
        dy = self.target.pos[1] - self.pos[1]
        dist = hypot(dx, dy)
        direction = [dx / dist, dy / dist]
        self.shoot(direction)
        # Bullet([self.pos[0], self.pos[1]], [dx / dist, dy / dist], self.damage, self.bullet_sprites)

    def shoot(self, direction):
        pass

    def update(self):
        screen.blit(self.stand_surf, self.stand_rect)
        screen.blit(self.image, self.rect)
        pygame.draw.circle(screen, self.radius_color, (self.pos[0], self.pos[1]), self.range, 2)
        self.get_direction()
        self.rotate()
        self.shoot_timer.update()

class Machinegun_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 8
        self.damage = 1
        self.type = 'base'
        self.image = TOWER_SURFS['mg']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 500
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)
    
    def shoot(self, direction):
        Mg_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Machinegun_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 2
        self.type = 'mid'
        self.image = TOWER_SURFS['mg2']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 250
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Mg_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Machinegun_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 3
        self.type = 'max'
        self.image = TOWER_SURFS['mg3']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 125
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Mg_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Cannon_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 2
        self.type = 'base'
        self.image = TOWER_SURFS['cannon']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1500
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Cannon_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Cannon_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 3
        self.damage = 4
        self.type = 'mid'
        self.image = TOWER_SURFS['cannon2']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1125
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Cannon_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Cannon_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 2
        self.damage = 6
        self.type = 'max'
        self.image = TOWER_SURFS['cannon3']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 750
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Cannon_bullet([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Missilelauncher_base(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 12
        self.damage = 3
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 1200
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Missile([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Missilelauncher_mid(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 9
        self.damage = 6
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher2']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 700
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Missile([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)

class Missilelauncher_max(Tower):
    def __init__(self, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 9
        self.type = 'base'
        self.image = TOWER_SURFS['missile_launcher3']
        self.current_image = self.image
        self.rect = self.image.get_frect(center = self.pos)
        self.shoot_cooldown = 400
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, autostart=True)

    def shoot(self, direction):
        Missile([self.pos[0], self.pos[1]], direction, self.damage, self.bullet_sprites)