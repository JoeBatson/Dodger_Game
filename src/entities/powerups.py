import pygame
import config
import utils
from math import sin

POWERUP_COLORS = {
    "slow": config.SLOW_POWERUP_COLOR, 
    "shield": config.SHIELD_POWERUP_COLOR
    }


class Powerup:
    def __init__(self, x, y, kind):
        self.rect = pygame.Rect(x, y, config.POWERUP_SIZE, config.POWERUP_SIZE)
        self.kind = kind
        self.speed = config.POWERUP_SPEED
        self.spawn_time = pygame.time.get_ticks()
        self.pulse_speed = config.POWERUP_PULSE_SPEED
        self.color = (255, 255, 255)
        
    def update(self, moving=True):
        if moving:
            self.rect.y += self.speed
        self.update_color()

    def update_color(self):
        if self.kind == "double":
            time_alive = pygame.time.get_ticks() - self.spawn_time
            t = (sin(time_alive * self.pulse_speed) + 1) / 2
            self.color = utils.lerp_color(config.DOUBLE_POWERUP_COLOR_1, config.DOUBLE_POWERUP_COLOR_2, t)

        else:
            self.color = POWERUP_COLORS.get(self.kind, (255, 255, 255))

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)