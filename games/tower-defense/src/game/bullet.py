from game.settings import *
from game.sprite import Sprite
from game.surfs import BULLET_SURFS, EXPLOSION_FRAMES

BULLET_STATS = {
    'mg': {
        'image_key': 'bullet_mg',
        'speed': 4096
    },
    'cannon': {
        'image_key': 'bullet_cannon',
        'speed': 2048,
    },
    'missile_launcher': {
        'image_key': 'missile',
        'speed': 1024
    },
}

class Bullet(Sprite):
    def __init__(self, type, pos, direction, damage, groups):
        super().__init__(groups)
        self.type = type
        self.pos = pygame.Vector2(pos)
        self.direction = pygame.Vector2(direction)
        self.damage = damage
        self.speed = BULLET_STATS[type]['speed']

        self.image = BULLET_SURFS[BULLET_STATS[type]['image_key']]
        self.rect = self.image.get_frect(center = self.pos)
        self.rotate()
        self.groups = groups

    def rotate(self):
        angle = -self.direction.as_polar()[1] - 90
        self.image = pygame.transform.rotozoom(self.image, angle, 1)
        self.rect = self.image.get_frect(center = self.pos)

    # Used for Polymorphism to reduce duplication
    def impact(self):
        if self.type == 'missile_launcher':
            Explosion(self.pos, self.damage, self.groups)
        self.kill()

    def update(self, dt):
        self.pos += self.direction * self.speed * dt
        self.rect.center = self.pos
        if not (0 <= self.pos.x <= WINDOW_WIDTH and 0 <= self.pos.y <= WINDOW_HEIGHT):
            self.kill()

class Explosion(Sprite):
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
    
    def update(self, dt):
        if pygame.time.get_ticks() - self.spawn_time >= self.lifetime:
            self.kill()
        self.animate(dt)