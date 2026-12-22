from utils.file_importer import load_image, load_images, load_images_named, load_image_states, scale_image
from game.settings import *
# from rich.pretty import pprint

ENEMY_FRAMES = load_image_states("assets", "images", "enemies", scale=3)

TOWER_SURFS = load_images_named('assets', 'images', 'towers', scale=0.5)
TOWER_SURFS['stand'] = scale_image(TOWER_SURFS['stand'], 0.9)

BULLET_SURFS = load_images_named('assets', 'images', 'bullets', scale=0.5)

EXPLOSION_FRAMES = load_images('assets', 'images', 'explosion', scale=0.1)

MAPS = {
    'mine': load_image('assets', 'maps', 'mine.png', scale=1),
    'ice': load_image('assets', 'maps', 'ice.png', scale=1),
    'hell': load_image('assets', 'maps', 'hell.png', scale=1)
}

LIFE_SURF = load_image("assets", "images", "life.png", scale=1/4)

BUTTON_SURF = load_image('assets', 'images', 'button.png')