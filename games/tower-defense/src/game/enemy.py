import math
from game.settings import *
from game.surfs import ENEMY_FRAMES

# arguments are used to define values that we might want to vary
# OR when the value we want needs to come from the parent class
class Enemy(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.pos = [WAY_POINTS[0][0], WAY_POINTS[0][1]]
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.frame_index = 0
        self.image = self.frames[0]
        self.animation_speed = 8
        self.rect = self.image.get_frect(center = self.pos)
        self.reached_end = False
        self.health = 1
        self.speed = 1
        self.target = 1

    def animate(self, dt):
        self.frame_index = self.frame_index + self.animation_speed * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]

    # TODO: add dt to decouple frame rate
    def move(self, dt):
        if self.target >= len(WAY_POINTS):
            self.reached_end = True
            return
        dx = WAY_POINTS[self.target][0] - self.pos[0]
        dy = WAY_POINTS[self.target][1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist < self.speed:
            self.target += 1
        else:
            self.pos[0] += (dx / dist) * self.speed * dt
            self.pos[1] += (dy / dist) * self.speed * dt
        self.rect.center = self.pos

    def update(self, dt):
        self.move(dt)
        self.animate(dt)
        screen.blit(self.image, self.rect)

class Green(Enemy):
    def __init__(self, groups):
        super().__init__(groups)
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.health = 1
        self.speed = 200

class Orange(Enemy):
    def __init__(self, groups):
        super().__init__(groups)
        self.type = 'orange'
        self.frames = ENEMY_FRAMES['orange']
        self.health = 4
        self.speed = 256

class Blue(Enemy):
    def __init__(self, groups):
        super().__init__(groups)
        self.type = 'blue'
        self.frames = ENEMY_FRAMES['blue']
        self.health = 2
        self.speed = 128