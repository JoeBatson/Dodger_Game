import pygame
from paths import font, sound, game_music, sprites_sheet
import config

def load_assets():
    fonts = {"menu": pygame.font.Font(font("Electrolize-Regular.ttf"), config.MENU_FONT_SIZE),
             "running_score": pygame.font.Font(font("Electrolize-Regular.ttf"), config.RUNNING_SCORE_FONT_SIZE),
             "info": pygame.font.Font(font("Electrolize-Regular.ttf"), config.INFO_FONT_SIZE)}
    
    music = {"menu": game_music("menu_waiting_screen.mp3"), 
             "game": game_music("main_game_music.mp3")}
    
    sounds = {"hit": pygame.mixer.Sound(sound("hit_sound1.wav")),
              "dodge": pygame.mixer.Sound(sound("dodge_sound1.wav")),
              "restart": pygame.mixer.Sound(sound("restart_sound.wav"))}
    
    sprites = {"title": pygame.image.load(sprites_sheet("DODGER.png"))}
    
    return {"fonts": fonts, "music": music, "sounds": sounds, "sprites": sprites}

def load_sprite_sheet(sheet, frame_width, frame_height, scale=1):
    frames = []
    sheet_width = sheet.get_width()
    sheet_height = sheet.get_height()

    for j in range(sheet_height // frame_height):
        for i in range(sheet_width // frame_width):
            frame = sheet.subsurface(pygame.Rect(i * frame_width, j * frame_height, frame_width, frame_height))

            if scale !=1:
                frame = pygame.transform.scale(frame, (frame_width * scale, frame_height * scale))

            frames.append(frame)

    return frames