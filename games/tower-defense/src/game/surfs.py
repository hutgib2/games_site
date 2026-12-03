from utils.file_importer import load_images, load_images_named, load_image_states
from game.settings import *
# from rich.pretty import pprint

ENEMY_FRAMES = load_image_states("assets", "images", "enemies", scale=4)

TOWER_SURFS = load_images_named('assets', 'images', 'towers', scale=0.5)
# pprint(ENEMY_FRAMES)
