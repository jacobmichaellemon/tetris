from settings import CELL_SIZE, SHAPE_COLORS, OFFSET_X, OFFSET_Y
import pygame

class Board:
    def __init__(self, rows=20, cols=10):
        self.rows = rows
        self.cols = cols
        self.board = [[0] * self.cols for _ in range(self.rows)]

    def detect_collision(self, piece, x_pos, y_pos):
        for r, row in enumerate(piece):
            for c, cell in enumerate(row):
                if cell != 0:  # Only check filled blocks of the tetromino
                    new_r = r + y_pos # board is accessed board[Y][X]... rows coresspond to the y offset and cols are x offset
                    new_c = c + x_pos
                    
                    # 1. Check Board Boundaries
                    if new_c < 0 or new_c >= self.cols or new_r >= self.rows:
                        return True
                    
                    # 2. Check overlap with existing blocks
                    if new_r >= 0 and self.board[new_r][new_c] != 0:
                        return True
        return False
    
    #Permanently writes the piece's shape into the board grid.
    def lock_piece(self, piece, x_pos, y_pos):
        for r, row in enumerate(piece):
            for c, cell in enumerate(row):
                if cell != 0:
                    target_row = r + y_pos
                    target_col = c + x_pos
                    
                    # Check to ensure we aren't locking outside the top of the board
                    # (This prevents IndexError if the game ends while a piece is at the top)
                    if 0 <= target_row < self.rows and 0 <= target_col < self.cols:
                        # We store the 'cell' value (e.g., 1, 2, 3) which represents 
                        # the color, so the board knows how to draw it later.
                        self.board[target_row][target_col] = cell

    
    def clear_lines(self):
        # 1. Create a list of all rows that are NOT full
        new_board = [row for row in self.board if 0 in row]
    
        # 2. Calculate how many lines were full (and thus removed)
        lines_cleared = self.rows - len(new_board)
        # 3. Add the empty rows back to the TOP of the new board
        for _ in range(lines_cleared):
            new_board.insert(0, [0 for _ in range(self.cols)])
    
        # 4. Update the actual board
        self.board = new_board
        return lines_cleared
    
    #Iterates through the 2D grid and draws locked blocks.
    def draw(self, screen):
        # Draw a border around the play area
        play_area_rect = pygame.Rect(OFFSET_X - 2, OFFSET_Y - 2, 
                                 (self.cols * CELL_SIZE) + 4, 
                                 (self.rows * CELL_SIZE) + 4)
        pygame.draw.rect(screen, (255, 255, 255), play_area_rect, 2) # White border


        for r, row in enumerate(self.board):
            for c, val in enumerate(row):
                # Only draw if the cell isn't empty (0)
                if val != 0:
                    # Calculate the pixel position
                    # x = column * tile_size, y = row * tile_size
                    rect = pygame.Rect(
                        OFFSET_X + (c * CELL_SIZE), 
                        OFFSET_Y +(r * CELL_SIZE), 
                        CELL_SIZE - 1, # -1 creates a small gap/grid effect
                        CELL_SIZE - 1
                    )
                    
                    # Get the color from your settings using the ID stored in the board
                    color = SHAPE_COLORS.get(val, (255, 255, 255))
                    pygame.draw.rect(screen, color, rect)