import math
from game.settings import *
from game.surfs import ENEMY_FRAMES
# arguments are used to define values that we might want to vary
# OR when the value we want needs to come from the parent class
class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.pos = pos
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.frame_index = 0
        self.image = self.frames[0]
        self.animation_speed = 8
        self.rect = self.image.get_frect(center = pos)

        self.health = 1
        self.speed = 1
        self.target = 1

    def animate(self, dt):
        self.frame_index = self.frame_index + self.animation_speed * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]

    # TODO: add dt to decouple frame rate
    def move(self):
        # if self.target >= len(WAY_POINTS):
        #     self.lives -= 1
        #     self.money += 1
            # if self.lives <= 0:
            #     self.running = False
            # self.kill()
            # return
        dx = WAY_POINTS[self.target][0] - self.pos[0]
        dy = WAY_POINTS[self.target][1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist < self.speed:
            self.target += 1
        else:
            self.pos[0] += (dx / dist) * self.speed
            self.pos[1] += (dy / dist) * self.speed
        self.rect.center = self.pos

    def update(self, dt):
        self.move()
        self.animate(dt)
        screen.blit(self.image, self.rect)

class Green(Enemy):
    def __init__(self, pos, groups):
        super().__init__(pos, groups)
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.health = 1
        self.speed = 1