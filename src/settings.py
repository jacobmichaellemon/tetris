GRID_DIMENSION_ROW = 10
GRID_DIMENSION_COL = 20
CELL_SIZE = 40

SCREEN_WIDTH = GRID_DIMENSION_ROW * CELL_SIZE
SCREEN_HEIGHT = GRID_DIMENSION_COL * CELL_SIZE

BACKGROUND_COLOR = (179, 177, 177)
GRID_LINE_COLOR = (0, 0, 0)

SHAPE_COLORS = {
    'I': (0, 255, 255),   # Cyan
    'J': (0, 0, 255),     # Blue
    'L': (255, 165, 0),   # Orange
    'O': (255, 255, 0),   # Yellow
    'S': (0, 255, 0),     # Green
    'T': (128, 0, 128),   # Purple
    'Z': (255, 0, 0)      # Red
}

SHAPES = {
    'I': [
        [0, 0, 0, 0],
        [1, 1, 1, 1],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ],
    'J': [
        [1, 0, 0],
        [1, 1, 1],
        [0, 0, 0]
    ],
    'L': [
        [0, 0, 1],
        [1, 1, 1],
        [0, 0, 0]
    ],
    'O': [
        [1, 1],
        [1, 1]
    ],
    'S': [
        [0, 1, 1],
        [1, 1, 0],
        [0, 0, 0]
    ],
    'T': [
        [0, 1, 0],
        [1, 1, 1],
        [0, 0, 0]
    ],
    'Z': [
        [1, 1, 0],
        [0, 1, 1],
        [0, 0, 0]
    ]
}

