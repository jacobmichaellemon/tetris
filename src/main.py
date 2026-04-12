from settings import SCREEN_HEIGHT, SCREEN_WIDTH, BACKGROUND_COLOR, FALL_SPEED, CELL_SIZE, OFFSET_X, OFFSET_Y, GRID_DIMENSION_ROW, SPAWN_POSITIONS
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
    tetromino = Tetromino(board)
    current_piece = tetromino.get_next_piece()

    hold_piece = None
    can_swap = True

    score = 0
    level = 1
    game_running = True

    print(f"Starting pieces queue: {tetromino.queue}")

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
                    tetromino.move_left()
            
                if event.key == pygame.K_RIGHT:
                    tetromino.move_right()

                if event.key == pygame.K_DOWN:
                    tetromino.move_down()

                if event.key == pygame.K_UP:
                    tetromino.rotate() 
                    pass
                if event.key == pygame.K_LSHIFT and can_swap:
                    can_swap = False
                    
                    if tetromino.hold_piece is None:
                        # First time holding: put current piece in hold, grab a new one
                        tetromino.hold_piece = tetromino.current_piece
                        print(f"This piece is being held: {tetromino.hold_piece}")
                        tetromino.current_piece = tetromino.get_next_piece()
                    else:
                        tetromino.swap_held_piece()

        # 2. Gravity / Automatic Fall
        if fall_time >= fall_speed:
            if not tetromino.move_down():
                # Piece hit the bottom
                board.lock_piece(tetromino.shape, tetromino.x, tetromino.y)
                num_lines = board.clear_lines()
                if num_lines > 0:
                    points = {0: 0, 1: 100, 2: 300, 3: 500, 4: 800}
                    print(f"LINES CLEARED: {num_lines} \nPOINTS EARNED: {(points[num_lines] * level)}")
                    score += points[num_lines] * level
            
                # Spawn the NEXT piece
                tetromino.current_piece = tetromino.get_next_piece()
                can_swap = True
            
                # Check for Game Over
                if board.detect_collision(tetromino.shape, tetromino.x, tetromino.y):
                    print("GAME OVER!!")
                    game_running = False
        
            fall_time = 0 # RESET the timer after a fall or lock

        board.draw(screen)
        tetromino.draw(screen)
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
