import os

BASE_DIR = os.path.dirname(__file__)

HIGHSCORE_FILE = os.path.join(BASE_DIR, "highscores.json")

#Used to control color change in score multiplier powerup
def lerp_color(c1, c2, t):
    return (int(c1[0] + (c2[0] - c1[0]) * t), int(c1[1] + (c2[1] - c1[1]) * t), int(c1[2] + (c2[2] - c1[2]) * t))

