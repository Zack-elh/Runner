import pygame

COIN_GOLD = (255, 223, 0)
COIN_SHINE = (255, 255, 150)
COIN_OUTLINE = (200, 150, 0)

class Coin:
    def __init__(self, x, y, game_speed):
        self.x = x
        self.y = y
        self.radius = 15
        self.game_speed = game_speed
        self.collected = False
    
    def update(self):
        self.x -= self.game_speed
    
    def draw(self, screen):
        pygame.draw.circle(screen, COIN_OUTLINE, (self.x, self.y), self.radius + 2)
        pygame.draw.circle(screen, COIN_GOLD, (self.x, self.y), self.radius)
        pygame.draw.circle(screen, COIN_SHINE, (self.x - 5, self.y - 5), 5)
    
    def get_rect(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
    
    def is_off_screen(self):
        return self.x < -self.radius