import pygame
import json
from .scene import Scene
from ui.text import Text
from utils import HIGHSCORE_FILE
import config


class Highscore(Scene):
    def __init__(self, game, score, score_index, score_rank):
        super().__init__(game)
        self.name = [" _ ", " _ ", " _ "]
        self.score = score
        self.index = 0
        self.score_index = score_index
        self.score_rank = score_rank

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.unicode.isalpha() and self.index <= 2:
                self.name[self.index] = " " + event.unicode + " "
                self.index += 1
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                if self.index != 0:
                    self.index -= 1
                if self.index >= 0:
                    self.name[self.index] = " _ "

            if event.key == pygame.K_RETURN:
                self.enter_name("".join(self.name).upper().replace(" ", ""))
                self.game.go_to_menu()

    def draw(self, screen):
        screen.fill((0, 0, 0))

        self.name_string = "".join(self.name).upper()
        self.congrats_text = ["New High Score!", f"You placed {self.score_rank}: {self.score}", self.name_string, "Press Enter when done"]

        x = self.game.WIDTH//2
        y = self.game.HEIGHT// 2 - 100

        for i in self.congrats_text:
            highscore_display = Text(i, self.game.fonts["menu"], config.MAIN_TEXT_COLOR, x, y, True)
            highscore_display.draw(screen)
            y += 50

    def check_score(self):
        with open(HIGHSCORE_FILE, "r") as file:
            data = json.load(file)

            for key in data:
                if self.score > data[key]:
                    
                    return True
                
    def enter_name(self, name):
        with open(HIGHSCORE_FILE, "r") as file:
            data = json.load(file)

            data_values = list(data.values())
            data_values.insert(self.score_index, [name, self.score])
            data_values.pop()

            for key, new_score in zip(data, data_values):
                data.update({key: new_score})

            with open(HIGHSCORE_FILE, "w") as file:
                 json.dump(data, file, indent=4)