from settings import SCREEN_HEIGHT, SCREEN_WIDTH, BACKGROUND_COLOR, FALL_SPEED, CELL_SIZE, OFFSET_X, OFFSET_Y, GRID_DIMENSION_ROW
from logic import Board
from sprites import Tetromino
import pygame

def main():
    print(f"Starting Tetris with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #TODO: Adjustable screen settings, full screen
    clock = pygame.time.Clock()
    
    fall_time = 0
    fall_speed = FALL_SPEED

    board = Board()
    current_piece = Tetromino(board) # first piece to fall


    score = 0
    level = 1
    game_running = True

    while game_running:
        dt = clock.tick(60)
        fall_time += dt / 1000

        screen.fill(BACKGROUND_COLOR)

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
                    current_piece.move_down()

                if event.key == pygame.K_UP:
                    current_piece.rotate() 
                    pass

        # 2. Gravity / Automatic Fall
        if fall_time >= fall_speed:
            if not current_piece.move_down():
                # Piece hit the bottom
                board.lock_piece(current_piece.shape, current_piece.x, current_piece.y)
                num_lines = board.clear_lines()
                if num_lines > 0:
                    points = {0: 0, 1: 100, 2: 300, 3: 500, 4: 800}
                    print(f"LINES CLEARED: {num_lines} \nPOINTS EARNED: {(points[num_lines] * level)}")
                    score += points[num_lines] * level
            
                # Spawn the NEXT piece
                current_piece = Tetromino(board)
            
                # Check for Game Over
                if board.detect_collision(current_piece.shape, current_piece.x, current_piece.y):
                    print("GAME OVER!!")
                    game_running = False
        
            fall_time = 0 # RESET the timer after a fall or lock

        board.draw(screen)
        current_piece.draw(screen)
        draw_ui(screen, score)
        pygame.display.flip()

def draw_ui(screen, score):
    text_x = OFFSET_X + (GRID_DIMENSION_ROW * CELL_SIZE) + 40
    # Draw a small black box under score
    pygame.draw.rect(screen, (0, 0, 0), (text_x, OFFSET_Y, 150, 50))
    font = pygame.font.SysFont('Arial', 24)
    score_surf = font.render(f'SCORE: {score}', True, (255, 255, 0))
    # Place it to the right of the play area
    screen.blit(score_surf, (OFFSET_X + (GRID_DIMENSION_ROW * CELL_SIZE) + 40, OFFSET_Y))

if __name__ == "__main__":
    main()
