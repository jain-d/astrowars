import pygame
from pygame.cursors import diamond
from constants import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # different type of cursor
    system = pygame.cursors.Cursor(pygame.SYSTEM_CURSOR_NO)
    diamond_bitmap_cursor = pygame.cursors.Cursor(*pygame.cursors.diamond)
    surf = pygame.Surface((40, 40))
    surf.fill((120, 50, 50))
    colored_cursor = pygame.cursors.Cursor((20, 20), surf)
    cursor_choice = [system, diamond_bitmap_cursor, colored_cursor]

    pygame.mouse.set_cursor(cursor_choice[1])

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("bisque")
        pygame.display.flip()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
