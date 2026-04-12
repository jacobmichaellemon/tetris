from settings import SCREEN_HEIGHT, SCREEN_WIDTH, BACKGROUND_COLOR, FALL_SPEED, CELL_SIZE, OFFSET_X, OFFSET_Y, GRID_DIMENSION_ROW, SHAPE_COLORS, SHAPES, COLOR_IDS
from logic import Board
from sprites import Tetromino
import pygame

def main():
    print(f"Starting Tetris with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    fall_time = 0
    fall_speed = FALL_SPEED

    board = Board()
    tetromino = Tetromino(board)
    tetromino.current_piece = tetromino.get_next_piece()

    hold_piece = None
    can_swap = True

    score = 900
    level = 1
    game_running = True
    background = BACKGROUND_COLOR

    while game_running:
        dt = clock.tick(60)
        fall_time += dt / 1000

        screen.fill(background)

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
                        tetromino.hold_piece_id = COLOR_IDS[tetromino.current_piece]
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
                    if score >= 1000 and level == 1:
                        level += 1
                        fall_speed = fall_speed - (.01)
                        background = (153, 250, 148)
                    elif score >= 2000 and level == 2:
                        level += 1
                        fall_speed = fall_speed - (.01)
                        background = (252, 106, 111)
            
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
        draw_ui(screen, score, level, tetromino.hold_piece, tetromino.queue)
        pygame.display.flip()

def draw_ui(screen, score, level, hold_piece, next_queue):
    # Base X position for the sidebar (right of the grid)
    ui_x = OFFSET_X + (GRID_DIMENSION_ROW * CELL_SIZE) + 40
    font = pygame.font.SysFont('Arial', 24)

    #offset groups for readabilty and easier to update in the future
    score_y_offset = OFFSET_Y
    level_y_offset = OFFSET_Y + 25
    holdlabel_y_offset = OFFSET_Y + 90
    holdbox_y_offset = OFFSET_Y + 120
    holdpiece_y_offset = OFFSET_Y + 130
    piece_queuelabel_offset = OFFSET_Y + 270
    piece_queue_offset = OFFSET_Y + 310


    # 1. DRAW SCORE
    score_surf = font.render(f'SCORE: {score}', True, (255, 255, 255))
    level_surf = font.render(f'LEVEL: {level}', True, (255, 255, 255))
    screen.blit(score_surf, (ui_x, score_y_offset))
    screen.blit(level_surf, (ui_x, level_y_offset))

    # 2. DRAW HOLD PIECE
    hold_label = font.render('HOLD', True, (255, 255, 255))
    screen.blit(hold_label, (ui_x, holdlabel_y_offset))
    # Draw a box for the hold piece
    pygame.draw.rect(screen, (50, 50, 50), (ui_x, holdbox_y_offset, 100, 100), 2)
    
    if hold_piece:
        matrix = SHAPES[hold_piece]
        draw_shape_preview(screen, matrix, ui_x + 10, holdpiece_y_offset)

    # 3. DRAW NEXT 5 QUEUE
    next_label = font.render('NEXT', True, (255, 255, 255))
    screen.blit(next_label, (ui_x, piece_queuelabel_offset))
    
    # Loop through first 5 pieces in the queue
    for i in range(5):
        shape_id = next_queue[i]
        matrix = SHAPES[shape_id]
        # Spacing them 70 pixels apart vertically
        draw_shape_preview(screen, matrix, ui_x + 10, piece_queue_offset + (i * 70), 15)

def draw_shape_preview(screen, shape_matrix, start_x, start_y, preview_block_size=20):
    # Total width we want to center within (assuming a max 4x4 matrix)
    container_size = 4 * preview_block_size
    
    # Calculate how many blocks wide/high this specific matrix is
    matrix_size = len(shape_matrix)
    
    # Calculate offset to center the matrix in our 4x4 container
    # (Container Width - Matrix Width) / 2
    offset_x = (container_size - (matrix_size * preview_block_size)) // 2
    offset_y = (container_size - (matrix_size * preview_block_size)) // 2

    for r, row in enumerate(shape_matrix):
        for c, val in enumerate(row):
            if val > 0:
                rect = (
                    start_x + offset_x + (c * preview_block_size), 
                    start_y + offset_y + (r * preview_block_size), 
                    preview_block_size - 1, 
                    preview_block_size - 1
                )
                pygame.draw.rect(screen, SHAPE_COLORS[val], rect)

if __name__ == "__main__":
    main()
