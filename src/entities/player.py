import pygame
import config


class Player:
    def __init__(self, x, y, width, height, speed, hitbox_padding=5):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed
        self.hitbox = pygame.Rect(
            x + hitbox_padding, 
            y + hitbox_padding, 
            width - 2 * hitbox_padding, 
            height - 2 * hitbox_padding
            )

    def move(self, keys, screen_width):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < screen_width:
            self.rect.x += self.speed

        self.hitbox.topleft = (self.rect.x + (self.rect.width - self.hitbox.width)//2,
                                self.rect.y + (self.rect.height - self.hitbox.height)//2)

    def draw(self, screen):
        pygame.draw.rect(screen, config.PLAYER_COLOR, self.rect)
        #pygame.draw.rect(screen, (255,0,0), self.hitbox, 1) #Visual hitbox for debugging