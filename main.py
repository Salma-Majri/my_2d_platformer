import pygame
import sys
from settings import *
from player import Player
from level import Level

# Initialize Pygame & Fonts
pygame.init()
font = pygame.font.SysFont(None, FONT_SIZE)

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

    # 2. Game updates (passing platforms and coins group)
    player.update(level.platform_list, level.coin_group)

    # 3. Drawing / Rendering
    screen.fill(BG_COLOR)  # Background
    
    # Draw platforms and coins
    level.draw(screen)
    
    # Draw player
    all_sprites.draw(screen)
    
    # Render and draw Score UI
    score_surf = font.render(f"Score: {player.score}", True, WHITE)
    screen.blit(score_surf, (20, 20))

    # Flip display
    pygame.display.flip()

    # 4. Control frame rate
    clock.tick(FPS)