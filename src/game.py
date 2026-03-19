import pygame
import sys
import config
from assets import load_assets 
from scenes.scene_manager import SceneManager
from scenes.game_scene import GameScene
from scenes.menu_scene import MenuScene
from scenes.info_scene import InfoScene


class Game:
    def __init__(self):
        
        pygame.mixer.init()

        pygame.display.set_caption(config.TITLE)

        self.clock = pygame.time.Clock()

        self.WIDTH = config.WIDTH
        self.HEIGHT = config.HEIGHT
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))

        self.overlay = pygame.Surface((self.WIDTH, self.HEIGHT))
        self.overlay.set_alpha(config.OVERLAY_ALPHA)
        self.overlay.fill(config.OVERLAY_FILL)

        self.assets = load_assets()
        self.fonts = self.assets["fonts"]
        self.music = self.assets["music"]
        self.sounds = self.assets["sounds"]
        self.sprites = self.assets["sprites"]

        self.current_music = None

        self.sounds["hit"].set_volume(config.VOLUME_HIT)
        self.sounds["dodge"].set_volume(config.VOLUME_DODGE)
        self.sounds["restart"].set_volume(config.VOLUME_RESTART)

        self.scene_manager = SceneManager()
        self.scene_manager.push(MenuScene(self))

    def run(self):
        running = True

        self.play_music(self.music["menu"], config.VOLUME_MENU_MUSIC)
        self.current_music = "MENU"

        while running:
            self.clock.tick(config.FPS)

            current_scene = self.scene_manager.current()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    current_scene.handle_event(event)
            
            current_scene.update()
            current_scene.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
        sys.exit()
        
    def play_music(self, music_file, volume=0.3):
        pygame.mixer.music.stop()
        pygame.mixer.music.load(music_file)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)

    def start_game(self):
        self.scene_manager.clear()

        scene = GameScene(self)
        self.scene_manager.push(scene)

        if self.current_music != "GAME":
            self.play_music(self.music['game'], config.VOLUME_GAME_MUSIC)
            self.current_music = "GAME"

    def go_to_menu(self):
        self.scene_manager.clear()

        self.scene_manager.push(MenuScene(self))

        self.play_music(self.music["menu"], config.VOLUME_MENU_MUSIC)
        self.current_music = "MENU"

    def go_to_info_scene(self):
        self.scene_manager.push(InfoScene(self))