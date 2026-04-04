from settings import SCREEN_HEIGHT, SCREEN_WIDTH, BACKGROUND_COLOR, FALL_SPEED
from logic import Board
from sprites import Tetromino
import pygame

def main():
    print(f"Starting Tetris with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #TODO: Adjustable screen settings, full screen
    clock = pygame.time.Clock()
    
    fall_time = 0
    fall_speed = FALL_SPEED

    board = Board()
    current_piece = Tetromino(board) # first piece to fall
    
    game_running = True

    while game_running:
        dt = clock.tick(60)
        fall_time += dt / 1000

        screen.fill(BACKGROUND_COLOR)

        # 1. Handle Input
        # (Pass commands to current_piece)
        # 1. Handle Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current_piece.move_left()
            
                if event.key == pygame.K_RIGHT:
                    current_piece.move_right()

                if event.key == pygame.K_DOWN:
                    # Optional: "Soft Drop" (Move down faster manually)
                    current_piece.move_down()

                if event.key == pygame.K_UP:
                    # This is usually where you call your rotation method!
                    # current_piece.rotate() 
                    pass

        # 2. Gravity / Automatic Fall
        if fall_time >= fall_speed:
            if not current_piece.move_down():
                # Piece hit the bottom
                board.lock_piece(current_piece.shape, current_piece.x, current_piece.y)
                board.clear_lines()
            
                # Spawn the NEXT piece
                current_piece = Tetromino(board)
            
                # Check for Game Over
                if board.detect_collision(current_piece.shape, current_piece.x, current_piece.y):
                    game_running = False
        
            fall_time = 0 # RESET the timer after a fall or lock

        board.draw(screen)
        current_piece.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()
