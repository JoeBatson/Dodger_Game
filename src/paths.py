import os

# scr
BASE_DIR = os.path.dirname(__file__)

# project root
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# assets root
ASSETS_DIR = os.path.join(PROJECT_ROOT, "assets")

# assets categories
FONTS_DIR = os.path.join(ASSETS_DIR, "game_fonts")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")
MUSIC_DIR = os.path.join(ASSETS_DIR, "music")
SPRITES_DIR = os.path.join(ASSETS_DIR, "sprites")

def font(name):
    return os.path.join(FONTS_DIR, name)

def sound(name):
    return os.path.join(SOUNDS_DIR, name)

def game_music(name):
    return os.path.join(MUSIC_DIR, name)

def sprites_sheet(name):
    return os.path.join(SPRITES_DIR, name)