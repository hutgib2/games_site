import asyncio
from utils.button import InteractiveButton
from game.settings import *
from game.td import TowerDefense
from utils.textSprite import TextSprite
from game.surfs import MAPS

# Task: Map selection
# make an InteractiveButtons for each map image
# when the button is clicked, it starts the game with that map

# Extra !
# make the menu look nicer, e.g. bg color

class Menu:
    def __init__(self):
        # self.bg_image = pygame.image.load('assets/images/td.png')
        # self.bg_image = pygame.transform.smoothscale(self.bg_image, (WINDOW_WIDTH, WINDOW_HEIGHT))
        self.pending_game = None
        self.running = True
        self.menu_sprites = pygame.sprite.Group()
        self.game_over_sprites = pygame.sprite.Group()
        self.button_sprites = pygame.sprite.Group()
        self.score = None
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
            "Game Over",
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 6),
            self.game_over_color,
            self.title_size,
            self.game_over_sprites,
        )
        # Make a for loop to create the 3 buttons for each map 
        # on each iteration you need to shift the x pos
        spacing = WINDOW_WIDTH / 4
        for i, game_map in enumerate(list(MAPS.keys())):
            InteractiveButton(
                MAPS[game_map],
                (WINDOW_WIDTH / 4 + (i * spacing), WINDOW_HEIGHT / 2),
                (MAPS[game_map].get_width() / 5, MAPS[game_map].get_height() / 5),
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
            self.handle_events()
            screen.fill((0, 0, 0))
            # screen.blit(self.bg_image, (0, 100))
            if self.score != None:
                self.game_over_sprites.update()
                self.score_text.update()
            else:
                self.menu_sprites.update()
            self.button_sprites.update()

            pygame.display.update()
            await asyncio.sleep(0)

            if self.pending_game:
                self.score = await self.pending_game.run()
                self.score_text = TextSprite(
                    f"Final score: {self.score}",
                    (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 3),
                    self.game_over_color,
                    self.paragraph_size,
                    (),
                )
                self.pending_game = None
