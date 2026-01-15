import pygame
import random
from player import Player
from obstacle import Obstacle
from coin import Coin

pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

SKY_TOP = (135, 206, 250)
SKY_BOTTOM = (255, 182, 193)
GROUND = (70, 70, 70)
ROAD_LINE = (255, 255, 255)
TEXT_WHITE = (255, 255, 255)
TEXT_SHADOW = (50, 50, 50)

MEME_PHRASES = ["OH YEAH!", "NICE!", "LET'S GO!", "BRUH", "SHEESH!", "OOF", "DAMN!", "FIRE!"]

def create_beep_sound(frequency, duration):
    sample_rate = 22050
    n_samples = int(round(duration * sample_rate))
    buf = []
    for i in range(n_samples):
        value = int(32767 * 0.3 * ((i % int(sample_rate / frequency)) < int(sample_rate / frequency / 2)))
        buf.append([value, value])
    sound = pygame.sndarray.make_sound(buf)
    return sound

class Game:
    def __init__(self):
        pygame.init()
        self.WIDTH = 800
        self.HEIGHT = 600
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Endless Runner - Meme Edition")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.score = 0
        self.coins_collected = 0
        self.game_speed = 8
        self.ground_y = 450
        
        self.player = Player(100, self.ground_y - 60)
        self.obstacles = []
        self.coins = []
        self.obstacle_timer = 0
        self.coin_timer = 0
        
        self.meme_text = ""
        self.meme_timer = 0
        
        try:
            self.coin_sound = create_beep_sound(800, 0.1)
            self.game_over_sound = create_beep_sound(200, 0.3)
            print("✓ Sounds created successfully!")
        except:
            self.coin_sound = None
            self.game_over_sound = None
            print("✗ Sound creation failed - continuing without sound")
        
    def run(self):
        while self.running:
            self.clock.tick(60)
            self.handle_events()
            if not self.game_over:
                self.update()
            self.draw()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.__init__()
                else:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                        self.player.jump()
                    if event.key == pygame.K_DOWN:
                        self.player.slide()
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    self.player.stop_slide()
    
    def update(self):
        self.score += 1
        
        if self.score % 1000 == 0:
            self.game_speed += 1
        
        self.player.update()
        
        self.obstacle_timer += 1
        if self.obstacle_timer > 80:
            self.obstacles.append(Obstacle(self.WIDTH, self.ground_y, self.game_speed))
            self.obstacle_timer = 0
        
        self.coin_timer += 1
        if self.coin_timer > 60:
            coin_y = random.choice([self.ground_y - 100, self.ground_y - 150, self.ground_y - 200])
            self.coins.append(Coin(self.WIDTH, coin_y, self.game_speed))
            self.coin_timer = 0
        
        for obstacle in self.obstacles[:]:
            obstacle.update()
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)
            elif self.player.get_rect().colliderect(obstacle.get_rect()):
                self.game_over = True
                if self.game_over_sound:
                    self.game_over_sound.play()
        
        for coin in self.coins[:]:
            coin.update()
            if coin.is_off_screen():
                self.coins.remove(coin)
            elif self.player.get_rect().colliderect(coin.get_rect()):
                self.coins.remove(coin)
                self.coins_collected += 1
                self.meme_text = random.choice(MEME_PHRASES)
                self.meme_timer = 60
                if self.coin_sound:
                    self.coin_sound.play()
        
        if self.meme_timer > 0:
            self.meme_timer -= 1
    
    def draw(self):
        self.draw_gradient_sky()
        self.draw_ground()
        
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        
        for coin in self.coins:
            coin.draw(self.screen)
        
        self.player.draw(self.screen)
        self.draw_score()
        
        if self.meme_timer > 0:
            self.draw_meme_text()
        
        if self.game_over:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def draw_gradient_sky(self):
        for y in range(self.ground_y):
            ratio = y / self.ground_y
            r = int(SKY_TOP[0] + (SKY_BOTTOM[0] - SKY_TOP[0]) * ratio)
            g = int(SKY_TOP[1] + (SKY_BOTTOM[1] - SKY_TOP[1]) * ratio)
            b = int(SKY_TOP[2] + (SKY_BOTTOM[2] - SKY_TOP[2]) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.WIDTH, y))
    
    def draw_ground(self):
        pygame.draw.rect(self.screen, GROUND, (0, self.ground_y, self.WIDTH, self.HEIGHT - self.ground_y))
        for i in range(0, self.WIDTH, 100):
            pygame.draw.rect(self.screen, ROAD_LINE, (i, self.ground_y + 70, 60, 10))
    
    def draw_score(self):
        font = pygame.font.Font(None, 48)
        score_text = font.render(f'{self.score}', True, TEXT_WHITE)
        shadow_text = font.render(f'{self.score}', True, TEXT_SHADOW)
        self.screen.blit(shadow_text, (22, 22))
        self.screen.blit(score_text, (20, 20))
        
        coin_text = font.render(f'Coins: {self.coins_collected}', True, TEXT_WHITE)
        coin_shadow = font.render(f'Coins: {self.coins_collected}', True, TEXT_SHADOW)
        self.screen.blit(coin_shadow, (22, 62))
        self.screen.blit(coin_text, (20, 60))
    
    def draw_meme_text(self):
        font = pygame.font.Font(None, 64)
        text = font.render(self.meme_text, True, (255, 255, 0))
        shadow = font.render(self.meme_text, True, (0, 0, 0))
        x = self.player.x + 50
        y = self.player.y - 50
        self.screen.blit(shadow, (x + 2, y + 2))
        self.screen.blit(text, (x, y))
    
    def draw_game_over(self):
        overlay = pygame.Surface((self.WIDTH, self.HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        font_big = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 36)
        
        game_over_text = font_big.render('Game Over!', True, TEXT_WHITE)
        score_text = font_small.render(f'Score: {self.score}', True, TEXT_WHITE)
        coins_text = font_small.render(f'Coins: {self.coins_collected}', True, TEXT_WHITE)
        restart_text = font_small.render('Press SPACE to restart', True, TEXT_WHITE)
        
        self.screen.blit(game_over_text, (self.WIDTH // 2 - 150, 200))
        self.screen.blit(score_text, (self.WIDTH // 2 - 80, 300))
        self.screen.blit(coins_text, (self.WIDTH // 2 - 80, 340))
        self.screen.blit(restart_text, (self.WIDTH // 2 - 180, 400))