import math

from game.bullet import Cannon_bullet, Mg_bullet, Missile
from game.settings import *
from game.surfs import TOWER_SURFS
from game.timer import Timer
from utils.textSprite import TextSprite


TOWER_STATS = {
    "mg": [
        {
            "cost": 100,
            "range": WINDOW_WIDTH / 8,
            "damage": 1,
            "cooldown": 500,
            "image_key": "mg",
            "bullet": Mg_bullet,
        },
        {
            "cost": 250,
            "range": WINDOW_WIDTH / 6,
            "damage": 2,
            "cooldown": 250,
            "image_key": "mg2",
            "bullet": Mg_bullet,
        },
        {
            "cost": 1000,
            "range": WINDOW_WIDTH / 4,
            "damage": 3,
            "cooldown": 125,
            "image_key": "mg3",
            "bullet": Mg_bullet,
        },
    ],
    "cannon": [
        {
            "cost": 100,
            "range": WINDOW_WIDTH / 4,
            "damage": 2,
            "cooldown": 1500,
            "image_key": "cannon",
            "bullet": Cannon_bullet,
        },
        {
            "cost": 250,
            "range": WINDOW_WIDTH / 3,
            "damage": 4,
            "cooldown": 1125,
            "image_key": "cannon2",
            "bullet": Cannon_bullet,
        },
        {
            "cost": 1000,
            "range": WINDOW_WIDTH / 2,
            "damage": 6,
            "cooldown": 750,
            "image_key": "cannon3",
            "bullet": Cannon_bullet,
        },
    ],
    "missile_launcher": [
        {
            "cost": 200,
            "range": WINDOW_WIDTH / 12,
            "damage": 3,
            "cooldown": 1200,
            "image_key": "missile_launcher",
            "bullet": Missile,
        },
        {
            "cost": 500,
            "range": WINDOW_WIDTH / 9,
            "damage": 6,
            "cooldown": 700,
            "image_key": "missile_launcher2",
            "bullet": Missile,
        },
        {
            "cost": 2000,
            "range": WINDOW_WIDTH / 6,
            "damage": 9,
            "cooldown": 400,
            "image_key": "missile_launcher3",
            "bullet": Missile,
        },
    ],
}


class Tower(pygame.sprite.Sprite):
    def __init__(self, type, pos, enemy_sprites, bullet_sprites, groups):
        super().__init__(groups)
        self.pos = pygame.Vector2(pos)
        self.direction = pygame.Vector2()
        self.enemy_sprites = enemy_sprites
        self.bullet_sprites = bullet_sprites
        
        self.stand_surf = TOWER_SURFS["stand"]
        self.stand_rect = self.stand_surf.get_frect(center=self.pos)
        self.stand_hover = self.stand_surf.copy()
        self.stand_hover.set_alpha(128)

        self.type = type
        self.level = 0
        self.current_image = None
        self.target = None
        self.radius_color = (100, 100, 100)
        self.apply_stats()

    def apply_stats(self):
        stats = TOWER_STATS[self.type][self.level]
        self.range = stats["range"]
        self.damage = stats["damage"]
        self.shoot_cooldown = stats["cooldown"]
        self.shoot_timer = Timer(
            self.shoot_cooldown, self.fire, repeat=math.inf, autostart=True
        )
        self.bullet = stats["bullet"]
        surf = TOWER_SURFS[stats["image_key"]]
        if surf is not self.current_image:
            self.current_image = self.image = surf
            self.rect = self.image.get_frect(center=self.pos)

    @property
    def upgrade_cost(self):
        """Price of the next level, or None if maxed out."""
        if self.level + 1 < len(TOWER_STATS[self.type]):
            return TOWER_STATS[self.type][self.level + 1]["cost"]
        return None

    def upgrade_tower(self):
        # check if already at max level
        if self.upgrade_cost is None:
            return
        self.level += 1
        self.apply_stats()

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
        self.bullet(self.pos, direction, self.damage, self.bullet_sprites)

    def draw(self, game_state):
        if (
            self.rect.collidepoint(pygame.mouse.get_pos())
            and game_state == "build"
        ):
            pygame.draw.circle(screen, self.radius_color, self.pos, self.range, 2)
            image_hover = self.image.copy()
            image_hover.set_alpha(128)
            screen.blit(self.stand_hover, self.stand_rect)
            screen.blit(image_hover, self.rect)
            if self.upgrade_cost is not None:
                self.upgrade_text = TextSprite(
                    f"upgrade?\ncost: ${self.upgrade_cost}",
                    self.pos + pygame.Vector2(50, -50),
                    (255, 200, 0),
                    32,
                    (),
                    anchor="bottomleft",
                )
                screen.blit(self.upgrade_text.image, self.upgrade_text.rect)
        else:
            screen.blit(self.stand_surf, self.stand_rect)
            screen.blit(self.image, self.rect)

    def update(self):
        self.get_direction()
        self.rotate()
        self.shoot_timer.update()
