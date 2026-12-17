import xml.etree.ElementTree as ET
from random import choice

import pytmx
from game.enemy import Blue, Green, Orange
from game.settings import *
from game.surfs import BUTTON_SURF, LIFE_SURF, MAPS, TOWER_SURFS
from game.timer import Timer
from game.tower import Cannon_base, Machinegun_base, Missilelauncher_base
from utils.async_clock import AsyncClock
from utils.button import InteractiveButton
from utils.textSprite import TextSprite

# TODO: reorganise the code into classes (done)
# TODO: add images to game (done)
# TODO: add different types of enemy with different stats (done)
# TODO: add different types of tower (done)
# TODO: show tower pos before placing (done)
# TODO: redo the map design (done)
# TODO: prevent tower placement along path (done)
# TODO: copy over new utils and check working in game (done)

# TODO: handle upgrade of towers
# TODO: make enemy spawn cooldown slightly faster after every wave
# TODO: add more maps maybe?
# TODO: fix maths for shooting slightly in front of enemies


class TowerDefense:
    def __init__(self):
        self.running = True
        self.clock = AsyncClock(fps=60)
        self.tower_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.button_sprites = pygame.sprite.Group()
        self.text_sprites = pygame.sprite.Group()
        self.boundary_sprites = pygame.sprite.Group()
        self.spawn_timers = []
        self.cost = 100
        self.money = 100
        self.spawn_rate = 1000
        self.lives = 3
        self.current_wave = 0
        self.selected_type = None

        self.game_state = "build"  # defend || build || place
        self.load_map("assets/maps/td_mine.tmx")

        # Task: add boundary to game
        # - look at how we load collision in the surviving vampire
        # we need a group of boundary sprites
        # we want to block the placement of a tower if it collides with a boundary sprite

        self.prices = {
            "mg": 100,
            "cannon": 100,
            "missile": 200,
        }

        # TODO: SSOT for ranges
        self.ranges = {
            "mg": WINDOW_WIDTH / 8,
            "cannon": WINDOW_WIDTH / 4,
            "missile": WINDOW_WIDTH / 12,
        }

        self.start_button = InteractiveButton(
            BUTTON_SURF,
            (WINDOW_WIDTH / 1.15, WINDOW_HEIGHT / 16),
            (291, 100),
            "#FFFFFF",
            self.button_sprites,
            self.start_wave,
            "Start wave",
        )

        # tower buttons
        x_pos = WINDOW_WIDTH / 8
        spacing = 400
        self.tower_buttons = {}
        for i, tower in enumerate(["mg", "cannon", "missile"]):
            self.tower_buttons[tower] = InteractiveButton(
                BUTTON_SURF,
                (x_pos + i * spacing, WINDOW_HEIGHT / 1.15),
                (291, 100),
                "#FFFFFF",
                self.button_sprites,
                lambda t=tower: self.select_tower(t),
                text=tower.title(),
            )
            TextSprite(
                f"${self.prices[tower]}",
                (x_pos + i * spacing, WINDOW_HEIGHT / 1.05),
                (255, 220, 0),
                64,
                self.text_sprites,
            )

    # def load_map(self, tmx_path):
    #     tmx = pytmx.load_pygame(tmx_path)
    #     self.paths = []
    #     for path in tmx.get_layer_by_name("Paths"):
    #         self.paths.append([(x, y) for x, y in path.points])

    #     # one surface the size of the map, with every boundary shape drawn on it
    #     map_size = (tmx.width * tmx.tilewidth, tmx.height * tmx.tileheight)
    #     bounds_surf = pygame.Surface(map_size, pygame.SRCALPHA)
    #     for obj in tmx.get_layer_by_name("Bounds"):
    #         pygame.draw.polygon(bounds_surf, (255, 255, 255, 255), list(obj.as_points))

    #     self.bounds_mask = pygame.mask.from_surface(bounds_surf)
    #     for obj in tmx.get_layer_by_name("Bounds"):
    #         print(obj.name, "points:", getattr(obj, "points", None),
    #             "ellipse:", getattr(obj, "ellipse", None),
    #             "size:", obj.width, obj.height, "rot:", obj.rotation)
        

    def load_map(self, tmx_path):
        tmx = pytmx.load_pygame(tmx_path)
        self.paths = []
        for path in tmx.get_layer_by_name("Paths"):
            self.paths.append([(x, y) for x, y in path.points])
        
        # determines which shape Object and how to parse
        root = ET.parse(tmx_path).getroot()
        ellipse_ids = {int(o.get("id")) for o in root.iter("object")
                    if o.find("ellipse") is not None}

        map_size = (tmx.width * tmx.tilewidth, tmx.height * tmx.tileheight)
        bounds_surf = pygame.Surface(map_size, pygame.SRCALPHA)
        white = (255, 255, 255, 255)

        for obj in tmx.get_layer_by_name("Bounds"):
            if getattr(obj, "points", None):
                pygame.draw.polygon(bounds_surf, white, [(p[0], p[1]) for p in obj.points])
            elif obj.id in ellipse_ids:
                pygame.draw.ellipse(bounds_surf, white, pygame.Rect(obj.x, obj.y, obj.width, obj.height))
            else:
                pygame.draw.rect(bounds_surf, white, pygame.Rect(obj.x, obj.y, obj.width, obj.height))

        self.bounds_mask = pygame.mask.from_surface(bounds_surf)

        # debug overlay: semi-transparent mask
        self.bounds_overlay = self.bounds_mask.to_surface(
            setcolor=(255, 255, 255, 100),
            unsetcolor=(0, 0, 0, 0),
        )

    def point_out_of_bounds(self, pos):
        x, y = int(pos[0]), int(pos[1])
        w, h = self.bounds_mask.get_size()
        if not (0 <= x < w and 0 <= y < h):
            return True  # off the map counts as blocked
        return bool(self.bounds_mask.get_at((x, y)))

    def select_tower(self, type):
        self.game_state = "place"
        self.selected_type = type

    def check_enemies_reached_end(self):
        for enemy in self.enemy_sprites:
            if enemy.reached_end:
                self.lives -= 1
                self.money += 1
                if self.lives <= 0:
                    self.running = False
                enemy.kill()
                return

    def check_tower_buttons(self):
        # we want to check the buttons, and if the players money is
        # sufficient to buy the button, we activate it
        for tower in ["mg", "cannon", "missile"]:
            if self.money >= self.prices[tower]:
                self.tower_buttons[tower].reactivate()
            else:
                self.tower_buttons[tower].deactivate()

    def bullet_collision(self):
        collision_sprites = pygame.sprite.groupcollide(
            self.bullet_sprites,
            self.enemy_sprites,
            False,
            False,
            pygame.sprite.collide_mask,
        )
        for bullet, enemies in collision_sprites.items():
            for enemy in enemies:
                enemy.health -= bullet.damage
                bullet.impact()
                if enemy.health <= 0:
                    enemy.kill()
                    self.money += 1
                    if len(self.enemy_sprites) == 0 and self.game_state == "defend":
                        self.game_state = "build"
                        self.start_button.reactivate()

    def spawn_enemy(self, color):
        if self.game_state != "defend":
            return
        if color == "green":
            Green(choice(self.paths), self.enemy_sprites)
        elif color == "orange":
            Orange(choice(self.paths), self.enemy_sprites)
        elif color == "blue":
            Blue(choice(self.paths), self.enemy_sprites)

    def spawn_tower(self, pos, type):
        if type == "mg":
            Machinegun_base(
                TOWER_SURFS['mg'], pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites
            )
        elif type == "cannon":
            Cannon_base(
                TOWER_SURFS['cannon'], pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites
            )
        elif type == "missile":
            Missilelauncher_base(
                TOWER_SURFS['missile_launcher'], pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites
            )

    def start_wave(self):
        self.current_wave += 1
        self.spawn_rate *= 0.98
        self.game_state = "defend"
        self.spawn_timers = []
        for color in ["green", "blue", "orange"]:
            if self.current_wave >= START_ROUND[color]:
                spawn_count = (self.current_wave - START_ROUND[color]) * 5
                self.spawn_timers.append(
                    Timer(
                        self.spawn_rate,
                        lambda c=color: self.spawn_enemy(c),
                        repeat=spawn_count,
                        autostart=True,
                    )
                )
        self.start_button.deactivate()

    def draw_display(self):
        top_offset = 50
        left_offset = 50
        spacing = 90

        # Drawing Lives
        for i in range(self.lives):
            life_rect = LIFE_SURF.get_frect(
                topleft=(left_offset + (i * spacing), top_offset)
            )
            screen.blit(LIFE_SURF, life_rect)

        self.money_text = TextSprite(
            f"${self.money}",
            (left_offset, top_offset + spacing),
            "#85BB65",
            64,
            (),
            anchor="topleft",
        )
        self.wave_text = TextSprite(
            f"wave: {self.current_wave}",
            (left_offset, top_offset + 2 * spacing),
            "#FFFFFF",
            64,
            (),
            anchor="topleft",
        )
        self.money_text.update()
        self.wave_text.update()

    def create_red_mask(self, surf):
        mask = pygame.mask.from_surface(surf).to_surface()
        mask.set_colorkey('black')
        for x in range(mask.get_width()):
            for y in range(mask.get_height()):
                color = mask.get_at((x, y))
                if color == (255, 255, 255):
                    mask.set_at((x, y), (175, 0, 0))
        mask.set_alpha(128)
        return mask

    def draw_tower_preview(self):
        mouse_pos = pygame.mouse.get_pos()
        surf = TOWER_SURFS[self.selected_type].copy()
        if self.point_out_of_bounds(mouse_pos):
            surf = self.create_red_mask(surf)
        surf.set_alpha(128)
        rect = surf.get_frect(center=mouse_pos)
        screen.blit(surf, rect)
        pygame.draw.circle(
            screen,
            (100, 100, 100),
            mouse_pos,
            self.ranges[self.selected_type],
            2,
        )

    def draw_game(self):
        screen.fill((0, 0, 0))
        self.draw_map()
        self.draw_display()
        for tower in self.tower_sprites:
            tower.draw(self.game_state)
        for enemy in self.enemy_sprites:
            enemy.draw()
        for bullet in self.bullet_sprites:
            bullet.draw()

        if self.game_state == "place":
            self.draw_tower_preview()

        self.button_sprites.update()
        self.text_sprites.update()
        pygame.display.update()

    def draw_map(self):
        screen.blit(MAPS["mine"])
        
        # uncomment for debugging only
        # screen.blit(self.bounds_overlay, (0, 0))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_state == "build":
                    for button in self.button_sprites:
                        button.handle_event(event)
                    for tower in self.tower_sprites:
                        tower.handle_click(event)
                elif self.game_state == "place":
                    if event.button == 1:
                        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
                        if not self.point_out_of_bounds(mouse_pos):
                            self.spawn_tower(mouse_pos, self.selected_type)
                            self.money -= self.cost
                    self.game_state = "build"
                    self.selected_type = None

    async def run(self):
        while self.running:
            dt = await self.clock.tick() / 1000
            self.handle_events()
            self.tower_sprites.update()
            self.enemy_sprites.update(dt)
            self.bullet_sprites.update(dt)
            self.bullet_collision()
            self.check_enemies_reached_end()
            self.check_tower_buttons()

            for spawn_timer in self.spawn_timers:
                spawn_timer.update()

            self.draw_game()
