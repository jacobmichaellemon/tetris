# Grid info
GRID_DIMENSION_ROW = 10
GRID_DIMENSION_COL = 20
CELL_SIZE = 40

# UI Padding
PADDING = 20
SIDEBAR_WIDTH = 200

#Screen size
SCREEN_WIDTH = (GRID_DIMENSION_ROW * CELL_SIZE) + SIDEBAR_WIDTH + (PADDING * 2)
SCREEN_HEIGHT = (GRID_DIMENSION_COL * CELL_SIZE) + SIDEBAR_WIDTH + (PADDING * 2)

# The "Top-Left" corner of the actual Tetris grid
OFFSET_X = PADDING
OFFSET_Y = PADDING

BACKGROUND_COLOR = (179, 177, 177)
GRID_LINE_COLOR = (0, 0, 0)

FALL_SPEED = 0.5 # The piece drops every 0.5 seconds

SHAPES = {
    'I': [[0,0,0,0], [1,1,1,1], [0,0,0,0], [0,0,0,0]],
    'J': [[2,0,0], [2,2,2], [0,0,0]],
    'L': [[0,0,3], [3,3,3], [0,0,0]],
    'O': [[4,4], [4,4]],
    'S': [[0,5,5], [5,5,0], [0,0,0]],
    'T': [[0,6,0], [6,6,6], [0,0,0]],
    'Z': [[7,7,0], [0,7,7], [0,0,0]]
}

# Map those IDs to the colors
SHAPE_COLORS = {
    1: (0, 255, 255), # I
    2: (0, 0, 255),   # J
    3: (255, 165, 0), # L
    4: (255, 255, 0), # O
    5: (0, 255, 0),   # S
    6: (128, 0, 128), # T
    7: (255, 0, 0)    # Z
}

COLOR_IDS = {
    'I': 1,
    'J': 2,
    'L': 3,
    'O': 4,
    'S': 5,
    'T': 6,
    'Z': 7  
}

#to handle shapes not looking center when spawning, map them to their visual closest
SPAWN_POSITIONS = {
    'I': 3,
    'O': 4,
    'T': 3,
    'S': 3,
    'Z': 3,
    'J': 3,
    'L': 3
}

