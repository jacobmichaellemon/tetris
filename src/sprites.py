import random
from settings import SHAPES, SHAPE_COLORS, SPAWN_POSITIONS, CELL_SIZE, OFFSET_X, OFFSET_Y
import pygame

class Tetromino():

    def __init__(self, board):
        self.queue = Tetromino.get_new_bag() + Tetromino.get_new_bag()
        self.current_piece = Tetromino.get_next_piece(self)
        self.hold_piece = None
        self.shape = SHAPES[self.current_piece]

        match(self.current_piece):
            case 'I':
                self.id = 1
            case 'J':
                self.id = 2
            case 'L':
                self.id = 3
            case 'O':
                self.id = 4
            case 'S':
                self.id = 5
            case 'T':
                self.id = 6
            case 'Z':
                self.id = 7
            case _:
                raise Exception(f"Error creating tetromino with {self.shape}")
        
        self.color = SHAPE_COLORS[self.id]
        self.x = SPAWN_POSITIONS[self.current_piece]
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
    
    def get_new_bag():
        bag = list(SHAPES.keys())
        random.shuffle(bag)
        return bag

    def get_next_piece(self):
        # Pop the first piece in line
        next_piece = self.queue.pop(0) 

        self.shape = SHAPES[next_piece]

        match(next_piece):
            case 'I':
                self.id = 1
            case 'J':
                self.id = 2
            case 'L':
                self.id = 3
            case 'O':
                self.id = 4
            case 'S':
                self.id = 5
            case 'T':
                self.id = 6
            case 'Z':
                self.id = 7
            case _:
                raise Exception(f"Error creating tetromino with {self.shape}")
        
        self.color = SHAPE_COLORS[self.id]
        self.x = SPAWN_POSITIONS[next_piece]
        self.y = -1 # -1 to "scroll" in

        # If we have fewer than 5 pieces left, grab another 7-bag
        if len(self.queue) < 5:
            self.queue.extend(Tetromino.get_new_bag())

        return next_piece
    
    def swap_held_piece(self):
        print(f"SWAPPING {self.current_piece} FOR {self.hold_piece}")
        # Swap the current piece with the hold piece
        temp = self.current_piece
        self.current_piece = self.hold_piece
        self.hold_piece = temp

        # Reset the newly swapped current_piece!
        self.x = SPAWN_POSITIONS[self.current_piece]
        self.y = -1
        self.shape = SHAPES[self.current_piece]
        print(f"AFTER SWAP DATA: {self.__str__()}")
    

    def __str__(self):
        return f"Tetromino: COLOR {self.color} --- SHAPE: {self.shape} --- X: {self.x} --- Y: {self.y}"
        


