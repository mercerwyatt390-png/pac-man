from entity import Entity
from settings import PACMAN_SPEED, PACMAN_RADIUS
import pygame

class Pacman(Entity):
    def __init__(self, row, col):
        super().__init__(row, col, PACMAN_SPEED, PACMAN_RADIUS)

    def handle_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.requested_direction = pygame.Vector2(0, -1)
        elif keys[pygame.K_DOWN]:
            self.requested_direction = pygame.Vector2(0, 1)
        elif keys[pygame.K_LEFT]:
            self.requested_direction = pygame.Vector2(-1, 0)
        elif keys[pygame.K_RIGHT]:
            self.requested_direction = pygame.Vector2(1, 0)
