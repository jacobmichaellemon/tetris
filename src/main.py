from settings import SCREEN_HEIGHT, SCREEN_WIDTH, BACKGROUND_COLOR, SHAPE_COLORS, SHAPES
from logic import Board
from src.sprites import Tetromino
import pygame

def main():
    print(f"Starting Tetris with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #TODO: Adjustable screen settings, full screen
    game_running = True
    clock = pygame.time.Clock()
    dt = 0

    piece = Tetromino()
    

    #while game_running:
    #    dt = clock.tick(60)/1000 #60 FPS
    #    screen.fill(BACKGROUND_COLOR)
    #    pygame.display.flip()


if __name__ == "__main__":
    main()
