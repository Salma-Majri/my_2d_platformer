import pygame
from settings import *

class Level:
    def __init__(self):
        # Define platform rectangles: (x, y, width, height)
        self.platform_list = [
            pygame.Rect(100, 450, 200, 20),
            pygame.Rect(350, 350, 180, 20),
            pygame.Rect(150, 250, 200, 20),
            pygame.Rect(550, 200, 180, 20),
            pygame.Rect(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40) # Ground floor
        ]

    def draw(self, surface):
        for plat in self.platform_list:
            pygame.draw.rect(surface, GROUND_COLOR, plat)