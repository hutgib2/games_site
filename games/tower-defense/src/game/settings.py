import pygame

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(('Tower defense'))

WAY_POINTS = [
            (0, WINDOW_HEIGHT / 1.1),
            (WINDOW_WIDTH / 1.1, WINDOW_HEIGHT / 1.1),
            (WINDOW_WIDTH / 1.1, WINDOW_HEIGHT / 1.35),
            (WINDOW_WIDTH / 7, WINDOW_HEIGHT / 1.35),
            (WINDOW_WIDTH / 7, WINDOW_HEIGHT / 2),
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2),
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 3),
            (WINDOW_WIDTH / 2.5, WINDOW_HEIGHT / 3),
            (WINDOW_WIDTH / 2.5, WINDOW_HEIGHT / 10),
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 10),
            (WINDOW_WIDTH / 2, 0)
        ]