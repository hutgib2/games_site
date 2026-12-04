from game.settings import *
from game.surfs import BULLET_SURFS
from math import atan2, degrees

class Bullet(pygame.sprite.Sprite):
    def __init__(self, pos, direction, damage, groups):
        super().__init__(groups)
        self.pos = pos
        self.direction = direction
        self.damage = damage
        self.speed = None

    def rotate(self):
        angle = degrees(atan2(-self.direction[1], self.direction[0])) - 90
        self.image = pygame.transform.rotozoom(self.image, angle, 1)
        self.rect = self.image.get_frect(center = self.pos)
    
    def update(self, dt):
        self.pos[0] += self.direction[0] * self.speed * dt
        self.pos[1] += self.direction[1] * self.speed * dt
        self.rect = self.image.get_frect(center = self.pos)
        if self.pos[0] < 0 or self.pos[0] > WINDOW_WIDTH or self.pos[1] < 0 or self.pos[1] > WINDOW_HEIGHT:
            self.kill()

        screen.blit(self.image, self.rect)
            
        # collision logic should be in td.py
        # for enemy in self.enemy_sprites:
        #     dist = math.hypot(bullet.pos[0] - enemy.pos[0], bullet.pos[1] - enemy.pos[1])
        #     if dist < 32:
        #         enemy.health -= bullet.damage
        #         if bullet in self.bullet_sprites:
        #             bullet.kill()
        #         if enemy.health <= 0:
        #             enemy.kill()
        #             self.money += 1
        #         break

class Mg_bullet(Bullet):
    def __init__(self, pos, direction, damage, groups):
        super().__init__(pos, direction, damage, groups)
        self.image = BULLET_SURFS['bullet_mg']
        self.rect = self.image.get_frect(center = self.pos)
        self.speed = 2048
        self.rotate()

class Cannon_bullet(Bullet):
    def __init__(self, pos, direction, damage, groups):
        super().__init__(pos, direction, damage, groups)
        self.image = BULLET_SURFS['bullet_cannon']
        self.rect = self.image.get_frect(center = self.pos)
        self.speed = 1024
        self.rotate()

class Missile(Bullet):
    def __init__(self, pos, direction, damage, groups):
        super().__init__(pos, direction, damage, groups)
        self.image = BULLET_SURFS['missile']
        self.rect = self.image.get_frect(center = self.pos)
        self.speed = 512
        self.rotate()