import pygame
import json
from .scene import Scene
from utils import lerp_color, HIGHSCORE_FILE
import config
from math import sin
import random
from entities.player import Player
from entities.enemies import Enemy
from entities.powerups import Powerup
from .gameover_scene import GameOverScene
from .pause_scene import PauseScene
from .highscore_scene import Highscore


class GameScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.score = 0
        self.powerup_time = 0
        self.slow_timer = 0
        self.score_multiplier = 0
        self.score_color = config.SCORE_COLOR
        self.enemy_speed = config.ENEMY_BASE_SPEED
        self.slow_active = False
        self.shield_active = False
        self.powerups = []
        self.score_index = 0
        self.score_rank = ""
        self.player = Player(self.game.WIDTH//2 - config.PLAYER_WIDTH // 2, self.game.HEIGHT - config.PLAYER_Y_OFFSET, 
                             config.PLAYER_WIDTH, config.PLAYER_HEIGHT, config.PLAYER_SPEED)
        self.enemies = [Enemy(random.randint(0, self.game.WIDTH - config.ENEMY_SIZE), (i + 1) * config.ENEMY_Y_OFFSET, config.ENEMY_SIZE, 
                        config.ENEMY_BASE_SPEED) for i in range(6)]

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                self.game.scene_manager.push(PauseScene(self.game))

    def update(self):
        keys = pygame.key.get_pressed()
        
        #Multiplier timer
        if self.score_multiplier > 0 and pygame.time.get_ticks() >= self.powerup_time:
            self.score_multiplier = 0
            self.powerup_time = 0
            self.score_color = config.SCORE_COLOR

        #Slow active timer
        if self.slow_active and (pygame.time.get_ticks() - self.slow_timer) > config.SLOW_DURATION:
                self.slow_active = False

        #powerup spawn chance
        if random.randint(1, config.POWERUP_SPAWN_CHANCE) == 1:
            kind = random.choice(["slow", "shield", "double"])
            x = random.randint(0, self.game.WIDTH - 30)
            self.powerups.append(Powerup(x, -30, kind))

        #Update player movement
        self.player.move(keys, config.WIDTH)

        #Update enemy movement
        for enemy in self.enemies: 
            current_speed = self.enemy_speed * 0.4 if self.slow_active else self.enemy_speed
            enemy.speed = current_speed
            enemy.update()

            if enemy.rect.top > self.game.HEIGHT: 
                enemy.reset()  
                self.game.sounds["dodge"].play()
                if not self.slow_active:
                    self.enemy_speed += config.ENEMY_SPEED_INCREMENT

            #Player colliding with enemy
            if self.player.hitbox.colliderect(enemy.rect): 
                if self.shield_active:
                    self.shield_active = False
                    enemy.reset()

                else:
                    self.end_game()
                    return

        for powerup in self.powerups[:]:

            powerup.update()
            
            if powerup.rect.top > self.game.HEIGHT:
                self.powerups.remove(powerup)

            #Player colliding with powerup
            if self.player.rect.colliderect(powerup.rect):

                if powerup.kind == "slow":
                    self.slow_active = True
                    self.slow_timer = pygame.time.get_ticks()

                elif powerup.kind == "shield":
                    self.shield_active = True 

                elif powerup.kind == "double":
                    if self.score_multiplier == 0: 
                        self.score_multiplier = 9
                        self.powerup_time = pygame.time.get_ticks() + config.DOUBLE_POWERUP_DURATION
                    
                self.powerups.remove(powerup)

        self.score += 1
        self.score += self.score_multiplier
    
    def draw(self, screen):
        screen.fill((0, 0, 0)) 

        self.player.draw(screen)

        for enemy in self.enemies:
            enemy.draw(screen)

        for powerup in self.powerups:
            powerup.draw(screen)

        #Actives the blinking score while "double" powerup is active.
        if self.score_multiplier > 0:
            time_left = self.powerup_time - pygame.time.get_ticks()
            time_left = max(0, time_left)

            progress = 1 - (time_left / config.DOUBLE_POWERUP_DURATION)
            pulse_speed = 0.004 + progress * 0.1

            t = (sin(progress * 500 * pulse_speed) + 1) / 2
            self.score_color = lerp_color(config.DOUBLE_POWERUP_COLOR_1, config.DOUBLE_POWERUP_COLOR_2, t)
        else:
            self.score_color = config.SCORE_COLOR

        #Score running at the top left of the play screen.
        score_text = self.game.fonts["running_score"].render(f"Score: {self.score}", True, self.score_color)
        screen.blit(score_text, (10, 10))

        #Active shield drawn around player
        if self.shield_active:
            pygame.draw.circle(screen, (0, 200, 255), self.player.rect.center, 40, 2)

    def check_score(self):
        with open(HIGHSCORE_FILE, "r") as file:
            data = json.load(file)

            for index, key in enumerate(data):
                if self.score > data[key][1]:
                    self.score_index = index
                    self.score_rank = key
                    return True

    def end_game(self):
        pygame.mixer.music.stop()
        self.game.sounds["hit"].play()

        if self.check_score():
            self.game.scene_manager.replace(Highscore(self.game, self.score, self.score_index, self.score_rank))
            self.game.current_music = "MENU"

        else:
            self.game.scene_manager.replace(GameOverScene(self.game, self.score))
            self.game.current_music = "MENU"

        return True