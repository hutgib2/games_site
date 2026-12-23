import pygame
# from rich.pretty import pprint

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
# WINDOW_WIDTH, WINDOW_HEIGHT = screen.get_size()

pygame.display.set_caption(('Tower Defense'))

START_ROUND = {
    'green': 0,
    'blue': 5,
    'orange': 15,
}
