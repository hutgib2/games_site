import math

from game.bullet import Cannon_bullet, Mg_bullet, Missile
from game.settings import *
from game.surfs import TOWER_SURFS
from game.timer import Timer
from utils.textSprite import TextSprite

# Task: Make the tower clickable
# 1. Read button.py and workout how we make it look clickable by changing the image on hover
# 2. Implement a similiar logic in a tower.py file
# 3. Determine how to detect clicks and display popup when tower is clicked

TOWER_PRICES = {
    'mg': 100,
    'mg2': 250,
    'mg3': 1000,
    'cannon': 100,
    'cannon2': 250,
    'cannon3': 1000,
    'missile': 200,
    'missile2': 500,
    'missile3': 2000
}

class Tower(pygame.sprite.Sprite):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(groups)
        self.pos = pygame.Vector2(pos)
        self.direction = pygame.Vector2()
        self.enemy_sprites = enemy_sprites
        self.bullet_sprites = bullet_sprites
        self.stand_surf = TOWER_SURFS["stand"]
        self.stand_rect = self.stand_surf.get_frect(center=self.pos)
        self.stand_hover = self.stand_surf.copy()
        self.stand_hover.set_alpha(128)
        self.image = surf
        self.current_image = surf
        self.rect = self.image.get_frect(center=self.pos)
        self.target = None
        self.radius_color = (100, 100, 100)
        self.shoot_timer = None
        self.upgrade_type = None

    def get_direction(self):
        self.target = self.get_target()
        if not self.target:
            return

        # offset = self.target.pos - self.pos
        offset = (
            self.target.pos + self.target.direction * self.target.speed * 0.3
        ) - self.pos

        self.direction = offset.normalize() if offset else pygame.Vector2()

    def rotate(self):
        if not self.target:
            return
        angle = -self.direction.as_polar()[1] - 90
        self.image = pygame.transform.rotozoom(self.current_image, angle, 1)
        self.rect = self.image.get_frect(center=self.pos)

    def get_target(self):
        furthest = None
        furthest_dist = -1
        for enemy in self.enemy_sprites:
            if (
                self.pos.distance_to(enemy.pos) < self.range
                and enemy.target > furthest_dist
            ):
                furthest = enemy
                furthest_dist = enemy.target
        return furthest

    def fire(self):
        if not self.target or not self.direction:
            return
        self.shoot(self.direction)

    def shoot(self, direction):
        pass

    def draw(self, game_state):
        pygame.draw.circle(screen, self.radius_color, self.pos, self.range, 2)
        if self.rect.collidepoint(pygame.mouse.get_pos()) and game_state == 'build' and self.upgrade_type != None:
            image_hover = self.image.copy()
            image_hover.set_alpha(128)
            screen.blit(self.stand_hover, self.stand_rect)
            screen.blit(image_hover, self.rect)
            self.upgrade_text = TextSprite(f"upgrade?\ncost: ${TOWER_PRICES[self.upgrade_type]}", self.pos + pygame.Vector2(50, -50), (255, 200, 0), 32, (), anchor='bottomleft')
            screen.blit(self.upgrade_text.image, self.upgrade_text.rect)
        else:
            screen.blit(self.stand_surf, self.stand_rect)
            screen.blit(self.image, self.rect)
    
    def handle_click(self, event):
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        ):
            # self.is_clicked()
            print('clicked')

    def update(self):
        self.get_direction()
        self.rotate()
        self.shoot_timer.update()


class Machinegun_base(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 8
        self.damage = 1
        self.type = 'mg'
        self.upgrade_type = 'mg2'
        self.shoot_cooldown = 500
        self.shoot_timer = Timer(
            self.shoot_cooldown, self.fire, repeat=math.inf, autostart=True
        )

    def shoot(self, direction):
        Mg_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Machinegun_mid(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 2
        self.shoot_cooldown = 250
        self.type = 'mg2'
        self.upgrade_type = 'mg3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Mg_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Machinegun_max(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 3
        self.shoot_cooldown = 125
        self.type = 'mg3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Mg_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Cannon_base(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 4
        self.damage = 2
        self.shoot_cooldown = 1500
        self.type = 'cannon'
        self.upgrade_type = 'cannon2'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Cannon_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Cannon_mid(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 3
        self.damage = 4
        self.shoot_cooldown = 1125
        self.type = 'cannon2'
        self.upgrade_type = 'cannon3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Cannon_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Cannon_max(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 2
        self.damage = 6
        self.shoot_cooldown = 750
        self.type = 'cannon3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Cannon_bullet(self.pos, direction, self.damage, self.bullet_sprites)


class Missilelauncher_base(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 12
        self.damage = 3
        self.shoot_cooldown = 1200
        self.type = 'missile'
        self.upgrade_type = 'missile2'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf, autostart=True)

    def shoot(self, direction):
        Missile(self.pos, direction, self.damage, self.bullet_sprites)


class Missilelauncher_mid(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 9
        self.damage = 6
        self.shoot_cooldown = 700
        self.type = 'missile2'
        self.upgrade_type = 'missile3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Missile(self.pos, direction, self.damage, self.bullet_sprites)


class Missilelauncher_max(Tower):
    def __init__(self, surf, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(surf, pos, enemy_sprites, bullet_sprites, groups)
        self.range = WINDOW_WIDTH / 6
        self.damage = 9
        self.shoot_cooldown = 400
        self.type = 'missile3'
        self.shoot_timer = Timer(self.shoot_cooldown, self.fire, repeat=math.inf,  autostart=True)

    def shoot(self, direction):
        Missile(self.pos, direction, self.damage, self.bullet_sprites)
