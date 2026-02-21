import pygame
from settings import TILE_SIZE


class Entity:
    def __init__(self, row, col, speed, radius=None):
        self.row = row
        self.col = col
        self.x = col * TILE_SIZE
        self.y = row * TILE_SIZE

        self.direction = pygame.Vector2(0, 0)
        self.requested_direction = pygame.Vector2(0, 0)
        self.speed = speed
        self.radius = radius if radius is not None else TILE_SIZE // 2 - 2

    def _current_tile(self):
        return int(self.y // TILE_SIZE), int(self.x // TILE_SIZE)

    def _is_aligned_to_grid(self, epsilon_pixels=0.01):
        target_x = round(self.x / TILE_SIZE) * TILE_SIZE
        target_y = round(self.y / TILE_SIZE) * TILE_SIZE
        return abs(self.x - target_x) <= epsilon_pixels and abs(self.y - target_y) <= epsilon_pixels

    def _snap_to_grid_center(self):
        row, col = self._current_tile()
        self.x = col * TILE_SIZE
        self.y = row * TILE_SIZE

    def _can_move_in_direction(self, maze, direction):
        if direction.x == 0 and direction.y == 0:
            return False

        row, col = self._current_tile()
        next_row = row + int(direction.y)
        next_col = col + int(direction.x)
        return not maze.is_wall(next_row, next_col)

    def move(self, maze):
        if self._is_aligned_to_grid():
            self._snap_to_grid_center()

            if self._can_move_in_direction(maze, self.requested_direction):
                self.direction = self.requested_direction.copy()

            if not self._can_move_in_direction(maze, self.direction):
                self.direction = pygame.Vector2(0, 0)

        if self.direction.x == 0 and self.direction.y == 0:
            return

        new_x = self.x + self.direction.x * self.speed
        new_y = self.y + self.direction.y * self.speed
        new_row = int(new_y // TILE_SIZE)
        new_col = int(new_x // TILE_SIZE)
        if maze.is_wall(new_row, new_col):
            self.direction = pygame.Vector2(0, 0)
        else:
            self.x = new_x
            self.y = new_y
