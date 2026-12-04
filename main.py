import pygame
import sys
from settings import *
from player import Player
from level import Level

# Initialize Pygame
pygame.init()

# Set up the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

# Instantiate game objects
player = Player(100, 380)
level = Level()
all_sprites = pygame.sprite.GroupSingle(player)

# Main Game Loop
running = True
while running:
    # 1. Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        
        # Jump event
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                player.jump()

    # 2. Game updates (passing platforms for collision checks)
    player.update(level.platform_list)

    # 3. Drawing / Rendering
    screen.fill(BG_COLOR)  # Background
    
    # Draw platforms
    level.draw(screen)
    
    # Draw player
    all_sprites.draw(screen)

    # Flip display
    pygame.display.flip()

    # 4. Control frame rate
    clock.tick(FPS)