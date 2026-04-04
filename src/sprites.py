import random
from settings import SHAPES, SHAPE_COLORS, SPAWN_POSITIONS, CELL_SIZE, OFFSET_X, OFFSET_Y
import pygame

class Tetromino():

    def __init__(self, board):
        self.id = random.randint(1, 7)
        self.color = SHAPE_COLORS[self.id]
        self.shape = None
        match(self.id):
            case 1:
                self.shape = SHAPES["I"]
                self.x = SPAWN_POSITIONS["I"]
            case 2:
                self.shape = SHAPES["J"]
                self.x = SPAWN_POSITIONS["J"]
            case 3:
                self.shape = SHAPES["L"]
                self.x = SPAWN_POSITIONS["L"]
            case 4:
                self.shape = SHAPES["O"]
                self.x = SPAWN_POSITIONS["O"]
            case 5:
                self.shape = SHAPES["S"]
                self.x = SPAWN_POSITIONS["S"]
            case 6:
                self.shape = SHAPES["T"]
                self.x = SPAWN_POSITIONS["T"]
            case 7:
                self.shape = SHAPES["Z"]
                self.x = SPAWN_POSITIONS["Z"]
            case _:
                raise Exception(f"Error creating tetromino with {self.id}")
        self.y = -1 # -1 to "scroll" in
        self.board = board

    def move(self, dx, dy):
        """
        A general movement method. 
        dx: change in x (-1 for left, 1 for right)
        dy: change in y (1 for down)
        """
        if not self.board.detect_collision(self.shape, self.x + dx, self.y + dy):
            self.x += dx
            self.y += dy
            return True
        return False

    def move_left(self):
        self.move(-1, 0)

    def move_right(self):
        self.move(1, 0)

    def move_down(self):
        # Returns False if it hits something (used to trigger locking)
        return self.move(0, 1)
    
    def rotate(self):
        if self.id == 4: return #'O' does not need to be rotated
        # 1. Save the old shape in case the rotation causes a collision
        old_shape = self.shape
    
        # 2. Perform the 90-degree clockwise rotation
        # zip(*shape) transposes the shape, and [::-1] reverses the rows
        new_shape = [list(row[::-1]) for row in zip(*self.shape)]
    
        # 3. Check if the new rotation is valid
        if not self.board.detect_collision(new_shape, self.x, self.y):
            self.shape = new_shape
        else:
            # Optional: Implement "Wall Kick" here TODO: create a test for these
            if not self.board.detect_collision(new_shape, self.x, self.y):
                self.shape = new_shape
            elif not self.board.detect_collision(new_shape, self.x - 1, self.y):
                self.x -= 1 # Kick it left
                self.shape = new_shape
            elif not self.board.detect_collision(new_shape, self.x + 1, self.y):
                self.x += 1 # Kick it right
                self.shape = new_shape
            pass

    #Draws the active moving piece on the screen
    def draw(self, screen):
        # Draw the ghost piece
        ghost_y = self.get_ghost_y()
        for r, row in enumerate(self.shape):
            for c, cell in enumerate(row):
                if cell != 0:
                    rect = pygame.Rect(
                        OFFSET_X + (self.x + c) * CELL_SIZE,
                        OFFSET_Y + (ghost_y + r) * CELL_SIZE,
                        CELL_SIZE - 1,
                        CELL_SIZE - 1
                    )
                    # Draw just the border or a very faint color
                    pygame.draw.rect(screen, (50, 50, 50), rect, 2) # '2' makes it an outline

        #Draw the actual piece
        for r, row in enumerate(self.shape):
            for c, cell in enumerate(row):
                if cell != 0:
                    # We multiply (self.x + c) and (self.y + r) 
                    # by CELL_SIZE to find the pixel coordinate.
                    rect = pygame.Rect(
                        OFFSET_X + (self.x + c) * CELL_SIZE,
                        OFFSET_Y + (self.y + r) * CELL_SIZE,
                        CELL_SIZE - 1,  # The -1 adds a nice border effect
                        CELL_SIZE - 1
                    )
                    
                    # Get the color from settings using the ID inside the shape
                    color = SHAPE_COLORS.get(cell, (255, 255, 255))
                    pygame.draw.rect(screen, color, rect)

    def get_ghost_y(self):
        ghost_y = self.y
        # Keep incrementing ghost_y until we hit something
        while not self.board.detect_collision(self.shape, self.x, ghost_y + 1):
            ghost_y += 1
        return ghost_y
    

    def __str__(self):
        return f"Tetromino: COLOR {self.color} --- SHAPE: {self.shape} --- X: {self.x} --- Y: {self.y}"
        


