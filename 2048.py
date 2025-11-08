import pygame
import random
import time

# Initialize pygame
pygame.init()

# Customizing the size of the window
win = pygame.display.set_mode((800, 800))
pygame.display.set_caption("2048")
clock = pygame.time.Clock()

# Constants
ROW_COLUMN = 5
WIDTH_HEIGHT = 100
MARGIN = (win.get_width() - (WIDTH_HEIGHT * ROW_COLUMN)) / (ROW_COLUMN + 1)
SQUARES = []  # List to hold square objects
EMPTY = None   # Empty square placeholder
TILE_COLOURS = {
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46)
}


# Square Class
class Square:
    def __init__(self, pos, shape, color, number):
        self.pos = pos  # Array position (row, col)
        self.shape = shape  # Actual shape (pygame.Rect)
        self.number = number  # Number on the square
        self.color = TILE_COLOURS[self.number]  # Color of the square
        self.font = pygame.font.Font(None, 30)  # Font for numbers
        self.merged = True
        self.number_text = self.font.render(str(self.number), True, (255, 255, 255))  # White text
        self.animation_progress = 0  # Track progress of animation (0 = start, 1 = end)
        self.start_pos = None  # Starting position for animation
        self.target_pos = None  # Target position for animation

    def update_shape(self, new_pos, new_number=None):
        """Update the pygame.Rect to reflect the new position."""
        # Calculate the pixel position of the target cell
        x_pos, y_pos = get_square_position(new_pos[0], new_pos[1])
        self.start_pos = self.shape.topleft  # Store the current position as the start
        self.target_pos = (x_pos, y_pos)  # Target position is the top-left corner of the target cell
        self.animation_progress = 0  # Reset animation progress

        if new_number is not None:
            self.number = new_number
            self.number_text = self.font.render(str(self.number), True, (255, 255, 255))  # Update the number

    def animate(self,speed):
        """Move the square incrementally based on animation progress."""
        if self.start_pos and self.target_pos:
            # Interpolate position based on animation progress
            x_pos = self.start_pos[0] + (self.target_pos[0] - self.start_pos[0]) * self.animation_progress
            y_pos = self.start_pos[1] + (self.target_pos[1] - self.start_pos[1]) * self.animation_progress
            self.shape.topleft = (x_pos, y_pos)  # Update the square's position

            self.animation_progress += speed # Update animation progress
            if self.animation_progress >= 1:
                self.animation_progress = 1  # Cap progress at 1 (end of animation)
                self.shape.topleft = self.target_pos  # Ensure final position is set correctly

    def draw(self, window):
        """Draw the square and the number on it."""
        self.color = self.color = TILE_COLOURS[self.number]
        pygame.draw.rect(window, self.color, self.shape)  # Draw the square
        # Center the number in the square
        text_rect = self.number_text.get_rect(center=self.shape.center)
        window.blit(self.number_text, text_rect)

    def __str__(self):
        return f"{self.pos}"

def get_square_position(row, col):
    """Convert array position (row, col) to actual screen position (pixel coordinates)."""
    x_pos = MARGIN + (WIDTH_HEIGHT * col) + (MARGIN * col)
    y_pos = MARGIN + (WIDTH_HEIGHT * row) + (MARGIN * row)
    return x_pos, y_pos


def get_square_position(x, i):
    """Convert array position (row, col) to actual screen position (pixel coordinates)."""
    x_pos = MARGIN + (WIDTH_HEIGHT * i) + (MARGIN * i)
    y_pos = MARGIN + (WIDTH_HEIGHT * x) + (MARGIN * x)
    return x_pos, y_pos

def create_random_square():
    """Creates a new square with a random number (2 or 4) at a random position."""
    # Find all empty spots
    empty_positions = [(r, c) for r in range(ROW_COLUMN) for c in range(ROW_COLUMN) if SQUARES[r][c] is EMPTY]
    
    if not empty_positions:
        print("No empty positions available.")
        return None
    
    # Choose a random empty spot
    pos = random.choice(empty_positions)
    
    # Random number for the square (2 or 4)
    number =  random.choice([2, 4]) 
    
    # Create the square at the selected position
    x_pos, y_pos = get_square_position(pos[0], pos[1])
    shape = pygame.Rect(x_pos, y_pos, WIDTH_HEIGHT, WIDTH_HEIGHT)
    
    # Create a square with a random number (2 or 4)
    square = Square(pos, shape, (200, 200, 200), number)
    
    # Place the square in the SQUARES grid
    SQUARES[pos[0]][pos[1]] = square
    return square

def RedrawGameWin(window, game_over=False):
    """Draw all squares in their current positions and state."""
    if game_over:
        window.fill((255, 0, 0))  # Fill the screen with red color

        # Display "Game Over" text
        font = pygame.font.Font(None, 50)
        game_over_text = font.render("Game Over!", True, (255, 255, 255))  # White text
        text_rect = game_over_text.get_rect(center=(win.get_width() // 2, win.get_height() // 2))
        window.blit(game_over_text, text_rect)  # Display the text in the center
        #reset_Game()


    else:
        window.fill((187, 173, 160))  # Background color for the window
    
    # Drawing the background for each square to make it appear like a grid
    for row in range(ROW_COLUMN):
        for col in range(ROW_COLUMN):
            # Draw the background for the grid cell (this helps visualize the grid)
            x_pos, y_pos = get_square_position(row, col)
            background_rect = pygame.Rect(x_pos, y_pos, WIDTH_HEIGHT, WIDTH_HEIGHT)
            pygame.draw.rect(window, (204, 192, 179), background_rect)  # Grayish color for the background

    # Animate and Draw all squares
    for row in SQUARES:
        for square in row:
            if square is not EMPTY:
                square.animate(0.1)  # Animate the movement
                square.draw(window)  # Draw the square

    pygame.display.update()

def handle_key_presses():
    """Handles key events like moving squares left, right, up, or down."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # If the window is closed
            return False
        if event.type == pygame.KEYDOWN:  # Handle key press once when key is pressed down
            if event.key == pygame.K_LEFT:
                move_square("left")
            elif event.key == pygame.K_RIGHT:
                move_square("right")
            elif event.key == pygame.K_UP:
                move_square("up")
            elif event.key == pygame.K_DOWN:
                move_square("down")
    return True

def get_adjacent_cells(r, c):
    """Returns a list of adjacent cells around the given position (r, c)."""
    adjacent_cells = []
    
    # Check if the cell above exists (r-1, c)
    if r > 0:  # Ensures it's within bounds
        adjacent_cells.append((r - 1, c))
    
    # Check if the cell below exists (r+1, c)
    if r < ROW_COLUMN - 1:  # Ensures it's within bounds
        adjacent_cells.append((r + 1, c))
    
    # Check if the cell to the left exists (r, c-1)
    if c > 0:  # Ensures it's within bounds
        adjacent_cells.append((r, c - 1))
    
    # Check if the cell to the right exists (r, c+1)
    if c < ROW_COLUMN - 1:  # Ensures it's within bounds
        adjacent_cells.append((r, c + 1))

    
    
    return adjacent_cells

def check_EndGame():
    # Check if there are any empty cells
    for row in SQUARES:
        for square in row:
            if square is EMPTY:
                return False  # The game is not over if there are empty spots

    # Check for possible moves by looking at adjacent cells
    for row in range(ROW_COLUMN):
        for col in range(ROW_COLUMN):
            square = SQUARES[row][col]
            if square is not EMPTY:
                adjacent_cells = get_adjacent_cells(row, col)  # Get the adjacent cells

                for adj_r, adj_c in adjacent_cells:
                    adj_square = SQUARES[adj_r][adj_c]
                    if adj_square is not EMPTY and adj_square.number == square.number:
                        return False  # Game is not over if adjacent squares can merge

    return True  # Game is over if no empty spots and no moves are left


def move_square(direction):
    for i in range(ROW_COLUMN):  # Loop through each column (or row if moving left/right)
        finished = False
        while not finished:
            finished = True  # Assume we are finished unless we move or merge something
            if direction == "left":
                # Move all squares to the left in each row
                for row in range(ROW_COLUMN):
                    for col in range(1, ROW_COLUMN):
                        square = SQUARES[row][col]
                        if square is not EMPTY:
                            pos = square.pos
                            # Move to the leftmost empty position
                            for new_col in range(col - 1, -1, -1):
                                nextsquare = SQUARES[row][new_col]
                                if nextsquare == EMPTY:
                                    # Move square left
                                    SQUARES[row][new_col] = square
                                    SQUARES[row][col] = EMPTY
                                    square.update_shape([row, new_col], square.number)
                                    finished = False
                                    break
                                elif nextsquare is not EMPTY and nextsquare.number == square.number and not nextsquare.merged:
                                    # Merge square to the left
                                    nextsquare.update_shape([row, new_col], nextsquare.number * 2)
                                    SQUARES[row][col] = EMPTY
                                    nextsquare.merged = True
                                    finished = False
                                    break
                                else:
                                    break

            elif direction == "right":
                # Move all squares to the right in each row
                for row in range(ROW_COLUMN):
                    for col in range(ROW_COLUMN - 2, -1, -1):
                        square = SQUARES[row][col]
                        if square is not EMPTY:
                            pos = square.pos
                            # Move to the rightmost empty position
                            for new_col in range(col + 1, ROW_COLUMN):
                                nextsquare = SQUARES[row][new_col]
                                if nextsquare == EMPTY:
                                    # Move square right
                                    SQUARES[row][new_col] = square
                                    SQUARES[row][col] = EMPTY
                                    square.update_shape([row, new_col], square.number)
                                    finished = False
                                    break
                                elif nextsquare is not EMPTY and nextsquare.number == square.number and not nextsquare.merged:
                                    # Merge square to the right
                                    nextsquare.update_shape([row, new_col], nextsquare.number * 2)
                                    SQUARES[row][col] = EMPTY
                                    nextsquare.merged = True
                                    finished = False
                                    break
                                else:
                                    break

            elif direction == "up":
                # Move all squares up in each column
                for col in range(ROW_COLUMN):
                    for row in range(1, ROW_COLUMN):
                        square = SQUARES[row][col]
                        if square is not EMPTY:
                            pos = square.pos
                            # Move to the topmost empty position
                            for new_row in range(row - 1, -1, -1):
                                nextsquare = SQUARES[new_row][col]
                                if nextsquare == EMPTY:
                                    # Move square up
                                    SQUARES[new_row][col] = square
                                    SQUARES[row][col] = EMPTY
                                    square.update_shape([new_row, col], square.number)
                                    finished = False
                                    break
                                elif nextsquare is not EMPTY and nextsquare.number == square.number and not nextsquare.merged:
                                    # Merge square up
                                    nextsquare.update_shape([new_row, col], nextsquare.number * 2)
                                    SQUARES[row][col] = EMPTY
                                    nextsquare.merged = True
                                    finished = False
                                    break
                                else:
                                    break

            elif direction == "down":
                # Move all squares down in each column
                for col in range(ROW_COLUMN):
                    for row in range(ROW_COLUMN - 2, -1, -1):
                        square = SQUARES[row][col]
                        if square is not EMPTY:
                            pos = square.pos
                            # Move to the bottommost empty position
                            for new_row in range(row + 1, ROW_COLUMN):
                                nextsquare = SQUARES[new_row][col]
                                if nextsquare == EMPTY:
                                    # Move square down
                                    SQUARES[new_row][col] = square
                                    SQUARES[row][col] = EMPTY
                                    square.update_shape([new_row, col], square.number)
                                    finished = False
                                    break
                                elif nextsquare is not EMPTY and nextsquare.number == square.number and not nextsquare.merged:
                                    # Merge square down
                                    nextsquare.update_shape([new_row, col], nextsquare.number * 2)
                                    SQUARES[row][col] = EMPTY
                                    nextsquare.merged = True
                                    finished = False
                                    break
                                else:
                                    break

    for row in SQUARES:
        for square in row:
            if square is not EMPTY:
                square.merged = False  # Reset merged flag for all squares
    create_random_square()  # Add a new random square after a move
    print(SQUARES)
def reset_Game():
    for row in range(ROW_COLUMN):
        for col in range(ROW_COLUMN):
            SQUARES[row][col] = EMPTY
    game_over = False
    create_random_square()
    create_random_square()
    time.sleep(3)
    RedrawGameWin(win,game_over=False)

# Initialize the grid with empty squares
SQUARES = [[EMPTY for _ in range(ROW_COLUMN)] for _ in range(ROW_COLUMN)]

# Create an initial random square
create_random_square()
create_random_square()

run = True
game_over = False
while run:
    clock.tick(60)  # Delay for smooth gameplay
    
    if game_over:
        # If the game is over, stop processing key presses
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # If the window is closed
                run = False
    else:
        run = handle_key_presses()  # Handle user input (key presses)
    
    # Check if the game is over and update the game over flag
    if check_EndGame():
        game_over = True  # Set game over flag
    # Redraw the game window, with red background if game over
    RedrawGameWin(win, game_over)  # Pass the game_over flag to the draw function
pygame.quit()  # Close pygame when the game ends
