import pygame
from .scene import Scene
from ui.text import Text
from entities.powerups import Powerup
import config


class InfoScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.x = self.game.WIDTH
        self.y = self.game.HEIGHT
        self.instruction_text = ["DODGER is a simple arcade style game.", 
                            "The goal is to dodge the red objects as", "long as possible to get the best score.",
                            "To help you along the way to victory collect", "powerups to increase your chances of survival."]
        self.powerups_text = ["Slow motion", "Shield", "Score Multiplier"]
        self.keys_text = []
        self.powerups = []
        self.x_pu = self.x// 6
        self.y_pu = self.y// 2.5
        self.powerup_display()
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                self.game.scene_manager.pop()

    def update(self):
        for i in self.powerups:
            i.update(False)
        
    def draw(self, screen):
        screen.fill((0, 0, 0))
        y_info = self.y//12
        y_pu_text = self.y// 2.5

        for line in self.instruction_text:
            info_display = Text(line, self.game.fonts["info"], config.MAIN_TEXT_COLOR, self.x//6, y_info)
            info_display.draw(screen)
            y_info += 25
        
        for line in self.powerups_text:
            powerup_display = Text(line, self.game.fonts["info"], config.MAIN_TEXT_COLOR, self.x_pu + 50, y_pu_text)
            powerup_display.draw(screen)
            y_pu_text += 80

        for i in self.powerups:
            i.draw(screen)

        menu_text = Text("Menu Screen: press m", self.game.fonts["menu"], config.MENU_TEXT_COLOR, self.game.WIDTH//2, self.game.HEIGHT - 100, True)
        menu_text.draw(screen)

    def powerup_display(self):
        for kind in ["slow", "shield", "double"]:
            self.powerups.append(Powerup(self.x_pu, self.y_pu, kind))
            self.y_pu += 80
        

        # powerup.update()
        # powerup.draw(screen)
        

        