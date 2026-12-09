import pytmx
from game.enemy import Blue, Green, Orange
from game.settings import *
from game.tower import Cannon_base
from utils.async_clock import AsyncClock
from utils.timer import Timer
from game.surfs import MAPS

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

class TowerDefense:
    def __init__(self):
        self.running = True
        self.clock = AsyncClock(fps=60)
        self.tower_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.spawn_timers = []
        self.cost = 100
        self.money = 100
        self.lives = 3
        self.current_wave = 0
        self.building = True
        self.wave_complete = False
        self.waypoints = self.load_waypoints('assets/maps/td_mine.tmx', 'Path')
        pprint(self.waypoints)
  
    def load_waypoints(self, tmx_path, path_name):
        tmx = pytmx.load_pygame(tmx_path)
        layer = tmx.get_layer_by_name(path_name)

        # Polyline version: points are relative to the object's x/y
        obj = layer[0]
        return [(obj.x + px, obj.y + py) for px, py in obj.points]

        # Points version, if you used individual markers:
        # objs = sorted(layer, key=lambda o: o.properties['order'])
        # return [(o.x, o.y) for o in objs]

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

    def spawn_enemy(self, color):
        # Orange(self.enemy_sprites)
        if color == 'green':
            Green(self.waypoints, self.enemy_sprites)
        elif color == 'orange':
            Orange(self.waypoints, self.enemy_sprites)
        elif color == 'blue':
            Blue(self.waypoints, self.enemy_sprites)
        print('Enemy')

    def spawn_tower(self, pos):
        Cannon_base(pos, self.enemy_sprites, self.bullet_sprites, self.tower_sprites)

    def start_wave(self):
        self.spawn_timers = []
        for color in ['green', 'blue', 'orange']:
            if self.current_wave >= START_ROUND[color]:
                spawn_count = (self.current_wave-START_ROUND[color]) * 5
                self.spawn_timers.append(Timer(1000, lambda c=color: self.spawn_enemy(c), repeat=spawn_count, autostart=True))

    def draw_build_phase(self):
        if self.building:
            font = pygame.font.SysFont(None, 128)
            text_pos = (3*WINDOW_WIDTH / 4, WINDOW_HEIGHT / 32)
            pygame.draw.rect(screen, (0, 80, 180), (text_pos[0] - WINDOW_WIDTH / 100, text_pos[1], WINDOW_WIDTH / 4, WINDOW_HEIGHT / 12))
            screen.blit(font.render('start wave', True, (255, 255, 255)), (text_pos[0], text_pos[1]))
            screen.blit(font.render(f'place tower: ${self.cost}', True, (255, 220, 0)), (33*WINDOW_WIDTH / 55, WINDOW_HEIGHT / 8))
   
    def draw_display(self):
        font = pygame.font.SysFont(None, 128)
        screen.blit(font.render(f"money: ${self.money}", True, (255,255,255)), (16, 16))
        screen.blit(font.render(f"current wave: {self.current_wave}", True, (255,255,255)), (16, 256))
        screen.blit(font.render(f"lives: {self.lives}", True, (255,255,255)), (16, 136))

    def draw_game(self):
        screen.fill((0, 0, 0))
        self.draw_map()
        self.draw_display()
        self.draw_build_phase()
        for tower in self.tower_sprites:
            tower.draw()
        for enemy in self.enemy_sprites:
            enemy.draw()
        for bullet in self.bullet_sprites:
            bullet.draw()
        pygame.display.update()

    def draw_map(self):
        # for i in range(len(WAY_POINTS)-1):
        #     pygame.draw.line(screen, (0, 255, 255), WAY_POINTS[i], WAY_POINTS[i+1], 64)
        screen.blit(MAPS['mine'])
        pass

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN and self.building:
                mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
                if pygame.Rect(WINDOW_WIDTH - 750, 20, 500, 100).collidepoint(mouse_pos):
                    self.building = False
                    self.wave_complete = False
                    self.start_wave()
                elif self.money >= self.cost:
                    self.spawn_tower(mouse_pos)
                    self.money -= self.cost
                    self.cost += 10

    async def run(self):
        while self.running:
            dt = await self.clock.tick() / 1000
            self.handle_events()
            self.tower_sprites.update()    
            self.enemy_sprites.update(dt)
            self.bullet_sprites.update(dt)
            self.bullet_collision()
            self.check_enemies_reached_end()
            for spawn_timer in self.spawn_timers:
                spawn_timer.update()
            if len(self.enemy_sprites) == 0 and not self.wave_complete:
                self.current_wave += 1
                self.wave_complete = True
                self.building = True
            
            self.draw_game()