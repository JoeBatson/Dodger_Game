import pygame
from ui.text import Text
from .scene import Scene
import config


class PauseScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.pause_text = "Game Paused: Press p to continue"

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                self.game.scene_manager.pop()

    def update(self):
        pass

    def draw(self, screen):
        previous = self.game.scene_manager.previous_scene()

        if previous:
            previous.draw(screen)
            
        screen.blit(self.game.overlay, (0, 0))

        pause_text_display = Text(self.pause_text, 
                                  self.game.fonts["menu"], 
                                  config.MAIN_TEXT_COLOR, 
                                  self.game.WIDTH//2, self.game.HEIGHT//2, 
                                  True
                                  )
        pause_text_display.draw(screen)
        
