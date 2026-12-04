import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        # Create a rectangular surface for the player
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        # Movement and physics vectors
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = PLAYER_SPEED
        self.gravity = GRAVITY
        self.jump_speed = JUMP_FORCE
        self.on_ground = False

    def get_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.direction.x = -1
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.direction.x = 1
        else:
            self.direction.x = 0

    def apply_gravity(self):
        self.direction.y += self.gravity
        self.rect.y += self.direction.y
        
        # Temporary ground limit for testing (bottom of screen)
        if self.rect.bottom >= SCREEN_HEIGHT - 50:
            self.rect.bottom = SCREEN_HEIGHT - 50
            self.direction.y = 0
            self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.direction.y = self.jump_speed
            self.on_ground = False

    def update(self):
        self.get_input()
        # Move horizontally
        self.rect.x += self.direction.x * self.speed
        # Apply vertical physics (gravity & jumping)
        self.apply_gravity()