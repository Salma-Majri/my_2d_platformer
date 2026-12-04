import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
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

    def jump(self):
        if self.on_ground:
            self.direction.y = self.jump_speed
            self.on_ground = False

    def handle_collisions(self, platforms):
        # 1. Horizontal movement and collision
        self.rect.x += self.direction.x * self.speed
        for plat in platforms:
            if self.rect.colliderect(plat):
                if self.direction.x > 0: # Moving right
                    self.rect.right = plat.left
                elif self.direction.x < 0: # Moving left
                    self.rect.left = plat.right

        # 2. Vertical movement and collision
        self.apply_gravity()
        self.on_ground = False
        for plat in platforms:
            if self.rect.colliderect(plat):
                if self.direction.y > 0: # Falling down
                    self.rect.bottom = plat.top
                    self.direction.y = 0
                    self.on_ground = True
                elif self.direction.y < 0: # Jumping up into a platform underside
                    self.rect.top = plat.bottom
                    self.direction.y = 0

    def update(self, platforms):
        self.get_input()
        self.handle_collisions(platforms)