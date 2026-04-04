import unittest
from src.logic import Board
from src.settings import SHAPES

class TestCollision(unittest.TestCase):
    def setUp(self):
        """Set up a standard 10x20 empty board."""
        self.board = Board()

    def test_within_bounds(self):
        """Should return False if piece is in the middle of an empty board."""
        self.assertFalse(self.board.detect_collision(SHAPES["O"], 5, 5))

    def test_hit_bottom(self):
        """Should return True if piece goes past the bottom row."""
        self.assertTrue(self.board.detect_collision(SHAPES["O"], 5, 19))

    def test_hit_left_wall(self):
        """Should return True if piece goes past the left wall."""
        self.assertTrue(self.board.detect_collision(SHAPES["O"], -1, 5))

    def test_hit_right_wall(self):
        """Should return True if piece goes past the right wall."""
        self.assertTrue(self.board.detect_collision(SHAPES["O"], 5, 10))

    def test_hit_existing_block(self):
        """Should return True if piece overlaps with a filled cell."""
        self.board.board[5][5] = 1 
        # Move the 'O' piece so its top-left corner is at (5, 5)
        # This means the piece's [0,0] index aligns with the board's [5,5]
        self.assertTrue(self.board.detect_collision(SHAPES["O"], 5, 5))