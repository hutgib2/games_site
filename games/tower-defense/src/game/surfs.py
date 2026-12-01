from utils.file_importer import load_images, load_image_states, load_image, scale_image
from game.settings import *
from os.path import join

ENEMY_FRAMES = {
    'green': load_images("assets", "images", "enemies", "green", scale=1)
}