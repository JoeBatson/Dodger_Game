import pygame
import json
from ui.text import Text
from sprites.title_animation import TitleAnimation
from assets import load_sprite_sheet 
from .scene import Scene
from utils import HIGHSCORE_FILE
import config


class MenuScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.menu_sprites = pygame.sprite.Group()
        title_frames = load_sprite_sheet(self.game.sprites["title"], 256, 64, scale=2)
        self.title = TitleAnimation(frames=title_frames, pos=(self.game.screen.get_width() // 2, 100), frame_delay=500)
        self.menu_sprites.add(self.title)
        self.scores_text = self.high_scores()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.game.start_game()
            elif event.key == pygame.K_i:
                self.game.go_to_info_scene()
        

    def draw(self, screen):
        screen.fill((0, 0, 0))

        now = pygame.time.get_ticks()
        self.menu_sprites.update(now)

        self.menu_sprites.draw(screen)

        high_score = Text("HIGH SCORES", self.game.fonts["menu"], config.MAIN_TEXT_COLOR, self.game.WIDTH//2, self.game.HEIGHT//3 + 20, True)
        high_score.draw(screen)

        x, y = self.game.WIDTH//3.75, self.game.HEIGHT// 2 - 40

        for rank, name_score, color in zip(self.scores_text, self.scores_text.values(), config.HIGH_SCORE_COLORS):
            high_scores_display = Text(rank, self.game.fonts["menu"], color, x, y)
            name_display = Text(name_score[0], self.game.fonts["menu"], color, x + 100, y)
            score_display = Text(str(name_score[1]), self.game.fonts["menu"], color, x + 350, y, False, True)
        
            high_scores_display.draw(screen)
            name_display.draw(screen)
            score_display.draw(screen)

            y += self.game.fonts["menu"].get_height() + 10

        info_menu_display = Text("Press i for instructions", self.game.fonts["info"], config.MAIN_TEXT_COLOR, self.game.WIDTH// 2, self.game.HEIGHT - 80, True)
        info_menu_display.draw(screen)

        start_display = Text("Press spacebar to start game", self.game.fonts["info"], config.MAIN_TEXT_COLOR, self.game.WIDTH// 2, self.game.HEIGHT - 40, True)
        start_display.draw(screen)

    def high_scores(self):
        with open(HIGHSCORE_FILE, "r") as file:
           data = json.load(file) 

           return data
