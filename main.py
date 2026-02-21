import pygame
from settings import *
from maze import Maze
from pacman import Pacman

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

maze = Maze()
pacman = Pacman(11, 2)  # Starting position for Pacman

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pacman.handle_input()
    pacman.move(maze)

    screen.fill((0, 0, 0))
    maze.draw(screen)

    pygame.draw.circle(screen, (255,255,0),
                       (int(pacman.x + TILE_SIZE // 2), int(pacman.y + TILE_SIZE // 2)), pacman.radius)

    pygame.display.flip()

pygame.quit()
