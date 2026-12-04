import pygame
from settings import *
from coin import Coin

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

        # Initialize coin sprite group and place coins above platforms
        self.coin_group = pygame.sprite.Group()
        self.setup_coins()

    def setup_coins(self):
        coin_positions = [
            (180, 410), (220, 410),
            (420, 310), (460, 310),
            (220, 210), (260, 210),
            (620, 160), (660, 160)
        ]
        for pos in coin_positions:
            self.coin_group.add(Coin(pos[0], pos[1]))

    def draw(self, surface):
        for plat in self.platform_list:
            pygame.draw.rect(surface, GROUND_COLOR, plat)
        self.coin_group.draw(surface)