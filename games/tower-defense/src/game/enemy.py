from game.settings import *
from game.sprite import Sprite
from game.surfs import ENEMY_FRAMES


# arguments are used to define values that we might want to vary
# OR when the value we want needs to come from the parent class
class Enemy(Sprite):
    def __init__(self, waypoints, groups):
        super().__init__(groups)
        self.pos = pygame.Vector2(waypoints[0])
        self.direction = pygame.Vector2()
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.frame_index = 0
        self.image = self.frames[0]
        self.animation_speed = 8
        self.rect = self.image.get_frect(center = self.pos)
        self.reached_end = False
        self.health = None
        self.speed = None
        self.target = 1
        self.waypoints = waypoints

    def animate(self, dt):
        self.frame_index = self.frame_index + self.animation_speed * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]

    def move(self, dt):
        distance_left = self.speed * dt

        while distance_left > 0 and not self.reached_end:
            if self.target >= len(self.waypoints):
                self.reached_end = True
                break

            offset = pygame.Vector2(self.waypoints[self.target]) - self.pos
            dist = offset.length()

            if dist <= distance_left:
                # snap exactly onto the waypoint, keep the leftover movement
                self.pos += offset
                distance_left -= dist
                self.target += 1
            else:
                self.direction = offset.normalize()
                self.pos += self.direction * distance_left
                distance_left = 0

        self.rect.center = self.pos

    def update(self, dt):
        self.move(dt)
        self.animate(dt)

class Green(Enemy):
    def __init__(self, waypoints, groups):
        super().__init__(waypoints, groups)
        self.type = 'green'
        self.frames = ENEMY_FRAMES['green']
        self.health = 1
        self.speed = 64

class Orange(Enemy):
    def __init__(self, waypoints, groups):
        super().__init__(waypoints, groups)
        self.type = 'orange'
        self.frames = ENEMY_FRAMES['orange']
        self.health = 4
        self.speed = 256

class Blue(Enemy):
    def __init__(self, waypoints, groups):
        super().__init__(waypoints, groups)
        self.type = 'blue'
        self.frames = ENEMY_FRAMES['blue']
        self.health = 2
        self.speed = 128