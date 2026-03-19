import pygame


class TitleAnimation(pygame.sprite.Sprite):
    def __init__(self, frames, pos, frame_delay=120):
        super().__init__()

        if not frames:
            raise ValueError("TitleAnimation received no frames")

        self.frames = frames
        self.frame_index = 0
        self.frame_delay = frame_delay
        self.last_update = 0 

        self.image = self.frames[0]
        self.rect = self.image.get_rect(center=pos)

    def update(self, now):
        if now - self.last_update >= self.frame_delay:
            self.last_update = now
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]

