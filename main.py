import pygame
import sys
from settings import *
from player import Player

# Initialize Pygame
pygame.init()

# Set up the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

# Instantiate player and sprite group
player = Player(100, 300)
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
        
        # Check for jump input (Space, Up Arrow, or W)
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                player.jump()

    # 2. Game updates
    all_sprites.update()

    # 3. Drawing / Rendering
    screen.fill(BG_COLOR)  # Background
    
    # Draw a temporary ground block at the bottom
    pygame.draw.rect(screen, GROUND_COLOR, (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))
    
    # Draw player
    all_sprites.draw(screen)

    # Flip display
    pygame.display.flip()

    # 4. Control frame rate
    clock.tick(FPS)