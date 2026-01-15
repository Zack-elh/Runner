import pygame

PLAYER_COLOR = (255, 87, 51)
PLAYER_OUTLINE = (200, 50, 30)

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 60
        self.velocity_y = 0
        self.jumping = False
        self.sliding = False
        self.gravity = 1
        self.jump_power = -18
        self.ground_y = y
        
    def jump(self):
        if not self.jumping and not self.sliding:
            self.jumping = True
            self.velocity_y = self.jump_power
    
    def slide(self):
        if not self.jumping:
            self.sliding = True
    
    def update(self):
        if self.jumping:
            self.velocity_y += self.gravity
            self.y += self.velocity_y
            
            if self.y >= self.ground_y:
                self.y = self.ground_y
                self.jumping = False
                self.velocity_y = 0
        
        if self.sliding:
            self.height = 30
        else:
            self.height = 60
    
    def stop_slide(self):
        self.sliding = False
    
    def draw(self, screen):
        pygame.draw.rect(screen, PLAYER_OUTLINE, (self.x - 2, self.y - 2, self.width + 4, self.height + 4), border_radius=10)
        pygame.draw.rect(screen, PLAYER_COLOR, (self.x, self.y, self.width, self.height), border_radius=10)
        
        eye_y = self.y + 15 if not self.sliding else self.y + 8
        pygame.draw.circle(screen, (255, 255, 255), (self.x + 12, eye_y), 5)
        pygame.draw.circle(screen, (255, 255, 255), (self.x + 28, eye_y), 5)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 12, eye_y), 3)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 28, eye_y), 3)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)