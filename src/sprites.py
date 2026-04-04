import random
from settings import SHAPES, SHAPE_COLORS, SPAWN_POSITIONS

class Tetromino():

    def __init__(self):
        rand_id = random.randint(1, 7)
        self.color = SHAPE_COLORS[rand_id]
        self.shape = None
        match(rand_id):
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
                raise Exception(f"Error creating tetromino with {rand_id}")
        self.y = -1 # -1 to "scroll" in

    def move(self, dx, dy):
        """
        A general movement method. 
        dx: change in x (-1 for left, 1 for right)
        dy: change in y (1 for down)
        """
        if not self.board.detect_collision(self.matrix, self.x + dx, self.y + dy):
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
    
    def __str__(self):
        return f"Tetromino: COLOR {self.color} --- SHAPE: {self.shape} --- X: {self.x} --- Y: {self.y}"
        


