import pygame
import random

TRAIN_COLOR = (255, 215, 0)
BARRIER_COLOR = (220, 20, 60)
OUTLINE_COLOR = (0, 0, 0)

class Obstacle:
    def __init__(self, x, ground_y, game_speed):
        self.x = x
        self.ground_y = ground_y
        self.game_speed = game_speed
        self.type = random.choice(['train', 'barrier'])
        
        if self.type == 'train':
            self.width = 60
            self.height = 80
            self.color = TRAIN_COLOR
        else:
            self.width = 40
            self.height = 60
            self.color = BARRIER_COLOR
        
        self.y = self.ground_y - self.height
    
    def update(self):
        self.x -= self.game_speed
    
    def draw(self, screen):
        pygame.draw.rect(screen, OUTLINE_COLOR, (self.x - 2, self.y - 2, self.width + 4, self.height + 4), border_radius=8)
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height), border_radius=8)
        
        if self.type == 'train':
            pygame.draw.rect(screen, (50, 50, 50), (self.x + 10, self.y + 10, 15, 20), border_radius=3)
            pygame.draw.rect(screen, (50, 50, 50), (self.x + 35, self.y + 10, 15, 20), border_radius=3)
            pygame.draw.circle(screen, (100, 100, 100), (self.x + 15, self.y + self.height - 10), 8)
            pygame.draw.circle(screen, (100, 100, 100), (self.x + 45, self.y + self.height - 10), 8)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def is_off_screen(self):
        return self.x < -self.width