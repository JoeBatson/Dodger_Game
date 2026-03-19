import pygame
from ui.text import Text
from .scene import Scene
import config

class GameOverScene(Scene):
    def __init__(self, game, final_score):
        super().__init__(game)
        self.final_score = final_score
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                self.game.sounds["restart"].play()
                self.game.start_game()

            elif event.key == pygame.K_m:
                self.game.go_to_menu()

    def update(self):
        pass

    def draw(self, screen):
        screen.blit(self.game.overlay, (0, 0))

        game_over_text = Text("Game Over", self.game.fonts["menu"], config.GAME_OVER_COLOR, self.game.WIDTH//2, self.game.HEIGHT//2 - 30, True)
        game_over_text.draw(screen)

        final_score_text = Text(f"Final Score: {self.final_score}", self.game.fonts["menu"], config.FINAL_SCORE_COLOR, self.game.WIDTH//2, self.game.HEIGHT//2, True)
        final_score_text.draw(screen)

        restart_text = Text("Restart: press r", self.game.fonts["menu"], config.MENU_TEXT_COLOR, self.game.WIDTH//2, self.game.HEIGHT//2 + 60, True)
        restart_text.draw(screen)

        menu_text = Text("Menu Screen: press m", self.game.fonts["menu"], config.MENU_TEXT_COLOR, self.game.WIDTH//2, self.game.HEIGHT//2 + 90, True)
        menu_text.draw(screen)