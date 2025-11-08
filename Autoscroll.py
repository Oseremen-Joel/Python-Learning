import pygame, time,random,math
pygame.init()

# Customizing the size of the window
WIDTH = 600
HEIGHT = 800
SQUARE_SIZE = 25

ROWS = HEIGHT // SQUARE_SIZE
COLS = (WIDTH - 200) // SQUARE_SIZE



EMPTY = None
Grid = [[EMPTY for col in range(COLS)] for row in range(ROWS)]

win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tetris")
clock = pygame.time.Clock()



class Shape:
    def __init__(self, coordinates,color):
        self.original_positions = [coord[:] for coord in coordinates]  # Store the original positions
        self.coordinates = coordinates  # Current positions of the shape
        self.hasLanded = False
        self.rotation = 90
        self.color = color

    def move(self, x, y):
        # Save the current positions in the grid before moving
        for coord in self.coordinates:
            Grid[coord[0]][coord[1]] = EMPTY  # Clear the current position

        temp_coord = [[coord[0] + y, coord[1] + x] for coord in self.coordinates]

        # Move the shape's coordinates
        
        # Check for boundary conditions before updating the grid
        if self.is_within_bounds(temp_coord):
            # Redraw the shape at the new positions

            self.coordinates = temp_coord
            for coord in self.coordinates:
                Grid[coord[0]][coord[1]] = self.color
            return True
        
        else:
            # Restore to the original position if move was blocked
            for coord in self.coordinates:
                Grid[coord[0]][coord[1]] = self.color  # Place the shape back at original positions
            return False  # Indicate that the move was blocked (the shape has landed)


    def restore(self):
        # Restore to original positions
        for coord in self.coordinates:
            Grid[coord[0]][coord[1]] = EMPTY  # Clear the current position
        self.coordinates = [coord[:] for coord in self.original_positions]  # Reset positions
        for coord in self.coordinates:
            Grid[coord[0]][coord[1]] = self.color  # Redraw the shape

    def is_within_bounds(self,coords):
        for coord in coords:
        
            # Check if the shape is within horizontal grid bounds
            if coord[0] < 0 or coord[0] >= ROWS or coord[1] < 0 or coord[1] >= COLS:
                return False

        # Check if the shape can move downward without colliding with anything beneath
        for coord in coords:
            # If it's at the bottom or there's another shape below it, return False
            if coord[0] >= ROWS or Grid[coord[0]][coord[1]] != EMPTY:
                if self.is_occupied(coord):
                    return False

        return True
    


    def is_occupied(self, coord):
         # Check if the cell in the grid is already occupied by another shape
        if coord[0] < 0 or coord[0] >= ROWS or coord[1] < 0 or coord[1] >= COLS:
            return True  # If it's out of bounds, treat it as occupied
        if Grid[coord[0]][coord[1]] != EMPTY and Grid[coord[0]][coord[1]] not in self.coordinates:
            return True  # If it's occupied by something other than the current shape
        return False


    def rotate(self,dir):
        print("dir")
        pivot = self.coordinates[1]  # For example, use the second coordinate as the pivot
        for coord in self.coordinates:
            Grid[coord[0]][coord[1]] = EMPTY
        # Perform the rotation by 90 degrees
        new_coordinates = []
        if dir == "Up":
            for coord in self.coordinates:
                # Translate the coordinate relative to the pivot point, rotate it, and then translate back
                x, y = coord[0] - pivot[0], coord[1] - pivot[1]  # Translate to pivot
                new_x, new_y = -y, x  # Rotate by 90 degrees counterclockwise
                new_coordinates.append([new_x + pivot[0], new_y + pivot[1]])  # Translate back

        elif dir == "Down":
            # Perform the rotation by 90 degrees clockwise
            for coord in self.coordinates:
                # Translate the coordinate relative to the pivot point, rotate it, and then translate back
                x, y = coord[0] - pivot[0], coord[1] - pivot[1]  # Translate to pivot
                new_x, new_y = y, -x  # Rotate by 90 degrees clockwise
                new_coordinates.append([new_x + pivot[0], new_y + pivot[1]])  # Translate back


         # Check for boundary conditions before updating the grid

        if self.is_within_bounds(new_coordinates):
            # Redraw the shape at the new positions
            
            self.coordinates = new_coordinates
            for coord in self.coordinates:
                Grid[coord[0]][coord[1]] = self.color
            return True
        
        else:
            # Restore to the original position if move was blocked
            for coord in self.coordinates:
                Grid[coord[0]][coord[1]] = self.color  # Place the shape back at original positions
            return False  # Indicate that the move was blocked (the shape has landed)
            
    
    
class KeyHandler:
    def __init__(self, key_delay=200):
        self.key_delay = key_delay  # Delay in milliseconds
        self.last_key_times = {}  # Store the last time each key was pressed
        self.actions = {}  # Store key actions
    
    def set_key_action(self, key, action):
        """Assign an action to a specific key."""
        self.actions[key] = action
    
    def handle_key_press(self, key, current_time):
        """Check if enough time has passed for a key press and execute its action."""
        if key not in self.last_key_times:
            self.last_key_times[key] = 0  # Initialize if the key hasn't been pressed before

        # Check if enough time has passed to process the key press
        if current_time - self.last_key_times[key] >= self.key_delay:
            self.last_key_times[key] = current_time  # Update last pressed time
            if key in self.actions:  # Execute the action associated with the key
                self.actions[key]()
               
                return True
        return False
        




    
L = [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]],(255,0,0)
T = [[0, 0], [0, 1], [0, 2], [1, 1], [2, 1]],(0,255,0)
LINE = [[0, 0], [0, 1], [0, 2]] , (0,0,255)
ZIGZAG = [[0, 0], [1, 0], [1, 1],[2, 1]], (255,0,255)
 


Folder = [LINE,L,T,ZIGZAG]


def RedrawGameWin(window,shape):
    window.fill((0, 0, 0))  # Fill the screen with black to remove any after-images
    for row in range(ROWS):
        for col in range(COLS):
            if Grid[row][col] == EMPTY:
                pygame.draw.rect(window, (255, 0, 0), (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 1)  # Draw the grid lines as red
            else:
                
                pygame.draw.rect(window, Grid[row][col], (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))  # Draw the grid lines as red

    pygame.display.update()  # Refresh the window to show any changes made

def randomShape(list):
    shape = random.choice(list)
    print(shape[1])
    return Shape(shape[0],shape[1])

def clearRow():
    clear = []
    for row in range(ROWS):
        complete = True
        for col in range(COLS):
            if Grid[row][col] == EMPTY:
                complete = False
        if complete:
            clear.append(row)
    return clear



            

current_shape = randomShape(Folder)
current_shape.restore()
#applyRotation(current_shape.coordinates)

#------- key presses ------#
key_handler = KeyHandler(key_delay=200)
key_handler.set_key_action(pygame.K_RIGHT, lambda: current_shape.move(1,0))
key_handler.set_key_action(pygame.K_LEFT, lambda: current_shape.move(-1, 0))
key_handler.set_key_action(pygame.K_SPACE, lambda: current_shape.rotate("Down"))


# Main loop variables
run = True
last_move_time = pygame.time.get_ticks()  # Store the time when the shape last moved
last_key_time = pygame.time.get_ticks()
move_delay = 250 # Delay in milliseconds (500 ms = 0.5 seconds for downward movement)



def is_game_over():
    # Check if any position in the top row is filled
    for col in range(COLS):
        if Grid[0][col] != EMPTY:
            return True
    return False

while run:
    clock.tick(27)  # Cap the frame rate of the game (this is the game loop delay)
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False  # Quit the game loop

    current_time = pygame.time.get_ticks()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        key_handler.handle_key_press(pygame.K_RIGHT, current_time)

    if keys[pygame.K_LEFT]:
        key_handler.handle_key_press(pygame.K_LEFT, current_time)

    if keys[pygame.K_SPACE]:
        key_handler.handle_key_press(pygame.K_SPACE, current_time)

        # Check if enough time has passed to move the shape down
   
    if current_time - last_move_time >= move_delay:
        if not current_shape.move(0, 1):  # Try to move the shape down by 1
            current_shape.hasLanded = True

            shapes_clear = clearRow()
            print(shapes_clear)
            for num in shapes_clear:
                for cols in range(COLS):
                    Grid[num][cols] = EMPTY
            

            if is_game_over():
                print("game over")
                run = False
           
            current_shape = randomShape(Folder)
            
            current_shape.restore()

            
            
            # If move is blocked (out of bounds), you can handle landing logic here.
            pass
        last_move_time = current_time


    RedrawGameWin(win,current_shape)

pygame.quit()
