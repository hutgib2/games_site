import pytmx
from game.enemy import Blue, Green, Orange
from game.settings import *
from game.tower import Machinegun_base, Cannon_base, Missilelauncher_base
from utils.async_clock import AsyncClock
from utils.timer import Timer
from game.surfs import MAPS, LIFE_SURF, START_WAVE_SURF, BUTTON_SURF, TOWER_SURFS
from game.button import InteractiveButton
from game.textSprite import TextSprite

# TODO: reorganise the code into classes (done)
# TODO: add images to game (done)
# TODO: add different types of enemy with different stats (done)
# TODO: add different types of tower (done)
# TODO: show tower pos before placing
# TODO: redo the map design
# TODO: create a menu showing the price of a tower to build and upgrade

# Bugs:
# TODO: fix why current wave is off by one
# TODO: make bullets shoot a little in front of enemy so they hit more likely

# TASK:
# we need a way to pay for a specific tower and then place only that
# create 3 InteractiveButtons, one for each tower (done)
# display the price underneath each button (done)
# if the player doesnt have enough money, the button is deactivated
# when they get enough, it activates and then can buy that tower

# When the button is clicked：
# - display semi transparent tower and range at mouse pos until next click

# On next click
# - deduct the money (done)
# - spawn tower at mouse position (done)
# - right click to cancel
# - stop displaying the preview (done)

class TowerDefense:
    def __init__(self):
        self.running = True
        self.clock = AsyncClock(fps=60)
        self.tower_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.button_sprites = pygame.sprite.Group()
        self.text_sprites = pygame.sprite.Group()
        self.spawn_timers = []
        self.cost = 100
        self.money = 100
        self.lives = 3
        self.current_wave = 0
        self.selected_type = None
        
        self.game_state = 'build' # defend || build || place
        self.waypoints = self.load_waypoints('assets/maps/td_mine.tmx', 'Path')

        self.prices = {
            'mg': 100,
            'cannon': 100,
            'missile': 200,
        }

        # TODO: SSOT for ranges
        self.ranges = {
            'mg': WINDOW_WIDTH / 8,
            'cannon': WINDOW_WIDTH / 4,
            'missile': WINDOW_WIDTH / 12,
        }
        
        InteractiveButton(START_WAVE_SURF, (WINDOW_WIDTH / 1.15, WINDOW_HEIGHT / 16), (360, 92), '#FFFFFF', self.button_sprites, self.start_wave)
        
        # tower buttons
        x_pos = WINDOW_WIDTH / 8
        spacing = 400
        self.tower_buttons = {}
        for i, tower in enumerate(['mg', 'cannon', 'missile']):
            self.tower_buttons[tower] = InteractiveButton(BUTTON_SURF, (x_pos + i * spacing, WINDOW_HEIGHT / 1.15), (360, 92), '#FFFFFF', self.button_sprites, lambda t=tower: self.select_tower(t), text=tower.title())        
            TextSprite(f"${self.prices[tower]}", (x_pos + i * spacing, WINDOW_HEIGHT / 1.05), (255, 220, 0), 64, self.text_sprites)

    # Task: add multiple paths
    # 1. add another polyline in Tiled
    # 2. change this function to load a list of paths
    # 3. when spawning an enemy, make a choice of which waypoints it will follow

    def load_waypoints(self, tmx_path, path_name):
        tmx = pytmx.load_pygame(tmx_path)
        layer = tmx.get_layer_by_name(path_name)

        # Polyline version: points are relative to the object's x/y
        obj = layer[0]
        return [(x, y) for x, y in obj.points]

    def select_tower(self, type):
        print(type)
        self.game_state = 'place'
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

    def bullet_collision(self):
        collision_sprites = pygame.sprite.groupcollide(self.bullet_sprites, self.enemy_sprites, False, False, pygame.sprite.collide_mask)
        for bullet, enemies in collision_sprites.items():
            for enemy in enemies:
                enemy.health -= bullet.damage
                bullet.impact()
                if enemy.health <= 0:
                    enemy.kill()
                    self.money += 1
                    if len(self.enemy_sprites) == 0 and self.game_state == 'defend':
                        self.game_state = 'build'

    def spawn_enemy(self, color):
        print('spawn enemy')
        if self.game_state != 'defend':
            return
        if color == 'green':
            Green(self.waypoints, self.enemy_sprites)
        elif color == 'orange':
            Orange(self.waypoints, self.enemy_sprites)
        elif color == 'blue':
            Blue(self.waypoints, self.enemy_sprites)

    def spawn_tower(self, pos, type):
        if type == 'mg':
            Machinegun_base(pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites)
        elif type == 'cannon':
            Cannon_base(pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites)
        elif type == 'missile':
            Missilelauncher_base(pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites)

    def start_wave(self):
        self.current_wave += 1
        self.game_state = 'defend'
        self.spawn_timers = []
        for color in ['green', 'blue', 'orange']:
            if self.current_wave >= START_ROUND[color]:
                spawn_count = (self.current_wave-START_ROUND[color]) * 5
                self.spawn_timers.append(Timer(1000, lambda c=color: self.spawn_enemy(c), repeat=spawn_count, autostart=True))

    def draw_display(self):
        top_offset = 50
        left_offset = 128
        spacing = 90

        # Drawing Lives
        for i in range(self.lives):
            life_rect = LIFE_SURF.get_frect(center = (left_offset + (i * spacing), top_offset))
            screen.blit(LIFE_SURF, life_rect)
        
        self.money_text = TextSprite(f"${self.money}", (left_offset, top_offset+spacing), '#85BB65', 64, ())
        self.wave_text = TextSprite(f"wave: {self.current_wave}", (left_offset, top_offset+2*spacing), '#FFFFFF', 64, ())
        self.money_text.update()
        self.wave_text.update()

    def draw_game(self):
        screen.fill((0, 0, 0))
        self.draw_map()
        self.draw_display()
        for tower in self.tower_sprites:
            tower.draw()
        for enemy in self.enemy_sprites:
            enemy.draw()
        for bullet in self.bullet_sprites:
            bullet.draw()

        if self.game_state == 'place':
            # draw tower selected type at mouse position
            surf = TOWER_SURFS[self.selected_type]
            rect = surf.get_frect(center=pygame.mouse.get_pos())
            screen.blit(surf, rect)
            # we need to draw the radius using the dict we just made
            pygame.draw.circle(screen, (100, 100, 100), pygame.mouse.get_pos(), self.ranges[self.selected_type], 2)
        
        self.button_sprites.update()
        self.text_sprites.update()
        pygame.display.update()

    def draw_map(self):
        screen.blit(MAPS['mine'])

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_state == 'build':
                    for button in self.button_sprites:
                        button.handle_event(event)
                elif self.game_state == 'place':
                    mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
                    self.spawn_tower(mouse_pos, self.selected_type)
                    self.money -= self.cost
                    self.game_state = 'build'
                    self.selected_type = None

    def check_tower_buttons(self):
        # we want to check the buttons, and if the players money is 
        # sufficient to buy the button, we activate it
        for tower in ['mg', 'cannon', 'missile']:
            if self.money >= self.prices[tower]:
                self.tower_buttons[tower].reactivate()
            else:
                self.tower_buttons[tower].deactivate()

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