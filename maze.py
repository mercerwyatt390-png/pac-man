import pygame
from settings import TILE_SIZE, ROWS, COLS, MAZE_PNG_PATH


class Maze:
    def __init__(self, png_path=MAZE_PNG_PATH, rows=ROWS, cols=COLS, wall_ratio_threshold=0.35):
        self.rows = rows
        self.cols = cols
        self.wall_ratio_threshold = wall_ratio_threshold
        self.image = pygame.image.load(png_path).convert_alpha()
        self.display_image = pygame.transform.scale(
            self.image,
            (self.cols * TILE_SIZE, self.rows * TILE_SIZE),
        )
        self.grid = self._load_grid_from_png(self.display_image)

    def _is_wall_pixel(self, color):
        r, g, b = color[:3]
        brightness = (r + g + b) / 3
        return brightness < 128

    def _load_grid_from_png(self, image):
        width, height = image.get_size()

        grid = []
        for row in range(self.rows):
            row_cells = []
            y0 = int(row * height / self.rows)
            y1 = int((row + 1) * height / self.rows)

            for col in range(self.cols):
                x0 = int(col * width / self.cols)
                x1 = int((col + 1) * width / self.cols)

                wall_pixels = 0
                total_pixels = max(1, (x1 - x0) * (y1 - y0))

                for y in range(y0, y1):
                    for x in range(x0, x1):
                        if self._is_wall_pixel(image.get_at((x, y))):
                            wall_pixels += 1

                wall_ratio = wall_pixels / total_pixels
                row_cells.append(1 if wall_ratio >= self.wall_ratio_threshold else 0)

            grid.append(row_cells)

        return grid

    def is_wall(self, row, col):
        if row < 0 or col < 0 or row >= self.rows or col >= self.cols:
            return True
        return self.grid[row][col] == 1

    def is_wall_pixel(self, x, y):
        ix = int(x)
        iy = int(y)

        width = self.cols * TILE_SIZE
        height = self.rows * TILE_SIZE
        if ix < 0 or iy < 0 or ix >= width or iy >= height:
            return True

        return self._is_wall_pixel(self.display_image.get_at((ix, iy)))

    def draw(self, screen):
        screen.blit(self.display_image, (0, 0))
