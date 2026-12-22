import asyncio
from utils.button import InteractiveButton
from utils.textSprite import TextSprite
from game.settings import *
from game.td import TowerDefense
from game.surfs import MAPS


class Menu:
    def __init__(self):
        self.pending_game = None
        self.running = True
        self.score = None
        
        self.menu_sprites = pygame.sprite.Group()
        self.game_over_sprites = pygame.sprite.Group()
        self.button_sprites = pygame.sprite.Group()
        
        self.bg_color = (16, 16, 16)
        self.text_color = (255, 255, 255)
        self.game_over_color = (128, 0, 0)
        
        self.title_size = WINDOW_WIDTH / 12
        self.paragraph_size = WINDOW_WIDTH / 24

        TextSprite(
            "Totally-a-tower defense",
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 6),
            self.text_color,
            self.title_size,
            self.menu_sprites,
        )
        TextSprite(
            "Select your map",
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2.25),
            self.text_color,
            self.paragraph_size,
            (self.menu_sprites, self.game_over_sprites),
        )
        TextSprite(
            "Game Over",
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 8),
            self.game_over_color,
            self.title_size,
            self.game_over_sprites,
        )
        
        map_spacing = WINDOW_WIDTH / 3
        for i, game_map in enumerate(list(MAPS.keys())):
            InteractiveButton(
                MAPS[game_map],
                (WINDOW_WIDTH / 6 + (i * map_spacing), WINDOW_HEIGHT / 1.4),
                (MAPS[game_map].get_width() / 3.2, MAPS[game_map].get_height() / 3.2),
                '#FFFFFF',
                self.button_sprites,
                lambda m=game_map: self.start_game(m)
            )

    def start_game(self, game_map):
        self.pending_game = TowerDefense(game_map)

    def handle_events(self):
        for event in pygame.event.get():
            for button in self.button_sprites:
                button.handle_event(event)
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                self.running = False

    async def run(self):
        while self.running:
            await asyncio.sleep(0)
            self.handle_events()

            # draw menu
            screen.fill(self.bg_color)
            if self.score != None:
                self.game_over_sprites.update()
                self.score_text.update()
            else:
                self.menu_sprites.update()
            self.button_sprites.update()
            pygame.display.update()

            # run game
            if self.pending_game:
                self.score = await self.pending_game.run()
                self.score_text = TextSprite(
                    f"Wave reached: {self.score}",
                    (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 3.5),
                    self.game_over_color,
                    self.paragraph_size,
                    (),
                )
                self.pending_game = None
