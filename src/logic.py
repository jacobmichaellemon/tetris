class Board:
    def __init__(self, rows=10, cols=20):
        self.rows = rows
        self.cols = cols
        self.board = [[0] * self.cols for _ in range(self.rows)]

    def detect_collision(self, piece, x_pos, y_pos):
        for r, row in enumerate(piece):
            for c, cell in enumerate(row):
                if cell != 0:  # Only check filled blocks of the tetromino
                    new_r = r + y_pos
                    new_c = c + x_pos
                    
                    # 1. Check Board Boundaries
                    if new_c < 0 or new_c >= self.cols or new_r >= self.rows:
                        return True
                    
                    # 2. Check overlap with existing blocks
                    if new_r >= 0 and self.board[new_r][new_c] != 0:
                        return True
        return False