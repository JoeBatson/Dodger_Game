import pygame
import config
import random


class Enemy:
    def __init__(self, x, y, size, speed):
        self.rect = pygame.Rect(x, y, size, size)
        self.speed = speed

    def update(self):
        self.rect.y += self.speed

    def reset(self):
        self.rect.x = random.randint(0, config.WIDTH - self.rect.width)
        self.rect.y = random.randint(config.ENEMY_Y_OFFSET, -config.ENEMY_SIZE) #Spawns enemies off screen

    def draw(self, screen):
        pygame.draw.rect(screen, config.ENEMY_COLOR, self.rect)
