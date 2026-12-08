from game.settings import *
from game.surfs import BULLET_SURFS, EXPLOSION_FRAMES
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
    
    # Used for Polymorphism to reduce duplication
    def impact(self):
        self.kill()

    def update(self, dt):
        self.pos[0] += self.direction[0] * self.speed * dt
        self.pos[1] += self.direction[1] * self.speed * dt
        self.rect = self.image.get_frect(center = self.pos)
        if self.pos[0] < 0 or self.pos[0] > WINDOW_WIDTH or self.pos[1] < 0 or self.pos[1] > WINDOW_HEIGHT:
            self.kill()

        screen.blit(self.image, self.rect)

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
        self.groups = groups

    def impact(self):
        Explosion(self.pos, self.damage, self.groups)
        self.kill()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, pos, damage, groups):
        super().__init__(groups)
        self.frames = EXPLOSION_FRAMES
        self.image = self.frames[0]
        self.rect = self.image.get_frect(center = pos)
        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = 250
        self.frame_index = 0
        self.animation_speed = 25
        self.damage = damage

    def impact(self):
        # TODO: stop explosion being so OP, it will take life on every frame
        pass

    def animate(self, dt):
        self.frame_index += self.animation_speed * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]
        screen.blit(self.image, self.rect)
    
    def update(self, dt):
        if pygame.time.get_ticks() - self.spawn_time >= self.lifetime:
            self.kill()
        self.animate(dt)