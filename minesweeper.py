import pygame, random, time # imports

# setting up the pygame workspace
pygame.init() # initialising the pygame workspace
pygame.display.set_caption("Mine") # setting the window caption
clock = pygame.time.Clock() # setting up the game clock
window = pygame.display.set_mode((640, 640)) # setting up the window display and resolution

# settinng up cell dimensions and grid, all cells are squares
ROWS, COLS = 16,16 # number of rows and columns for the grid
WIDTH = window.get_width() // ROWS # width of each cell
HEIGHT = window.get_width() // COLS # height of each cell

# colors for each number of mines for neutral cells (non-mine cells)
colors = {
    "1": (0, 204, 255),
    "2": (0, 255, 0),
    "3": (255, 51, 153),
    "4": (102, 0, 204),
}

# grid colours
light_green = (0, 255, 0) # Lighter green for unrevealed cells
dark_green = (0, 153, 51) # Darker green for unrevealed cells
light_gray = (220, 220, 220)  # Lighter gray for revealed cells
dark_gray = (180, 180, 180)  # Darker gray for revealed cells
red = (255,0,0) # red for revealed mines 

"""difficulty settings, the harder the difficulty the more mines
it is always a certain proportion of the grid that are mines"""
difficulties = {
    "easy": int(0.05 * (ROWS * COLS)), # 5% are mines
    "medium": int(0.15 * (ROWS * COLS)), # 15% are mines
    "hard": int(0.25 * (ROWS * COLS)), # 25% are mines
    "extreme": int(0.45 * (ROWS * COLS)), # 45% are mines
}

# cell class, helps to co-ordinate how cells behave and their properties
class Cell:
    def __init__(self, row, col): # initialising the properties
        self.row, self.col = row, col # setting the row and column number it's on
        self.state = 'neutral' # whether it is a mine ('mine') or not ('neutral')
        self.number = 0 # the number of mines near the cell (only for neutral cells)
        self.revealed = False # if it has been revealed (by clicking)
        self.font = pygame.font.SysFont('Segoe UI Emoji', 30) # setting the system font (it supports emojis)
        self.shape = pygame.Rect(WIDTH * col, HEIGHT * row, WIDTH, HEIGHT) # saving the shape of the cell
        self.is_flagged = False # to check if it has been flagged (as a mine)

    def draw(self, win): # draws the cell so it can be seen visually 
        if self.revealed: # if the cell is revealed, draws revealed cells 
            if self.state != 'mine': # for neutral cells
                if (self.row + self.col) % 2 == 0: # creates a checkerboard pattern 
                    pygame.draw.rect(win, light_gray, self.shape)
                else:
                    pygame.draw.rect(win, dark_gray, self.shape)

                if self.number > 0: # draws the number 
                    color = colors.get(str(self.number), (255, 255, 255)) # gets the color values from the color dictionary
                    text = self.font.render(str(self.number), True, color) # creates the text
                    win.blit(text, text.get_rect(center=self.shape.center)) # displays on the window at the centre of the cell
            else:
                pygame.draw.rect(win, red, self.shape) # draws a red shape if the mine is revealed
        else: # if the cell isn't revealed
            if (self.row + self.col) % 2 == 0: # creates a checkerbaord pattern
                pygame.draw.rect(win, light_green, self.shape)
            else:
                pygame.draw.rect(win, dark_green, self.shape)

            # Draw flag if the cell is flagged (only when unrevealed)
            if self.is_flagged:
                text = self.font.render("🚩", True, (255, 255, 255))
                win.blit(text, text.get_rect(center=self.shape.center))



    def find_area(self, grid): # finds mines near neutral cells
        if self.state == 'mine': # ends function if it's a mine, they cannot have numbers
            return
        """Sums the amount of mines found around a 3x3 area of the cell (excluding itself)"""
        self.number = sum(1 for dr in range(-1, 2) for dc in range(-1, 2) 
                          if (self.row + dr, self.col + dc) in grid and grid[(self.row + dr, self.col + dc)].state == 'mine')

class Game: # handles the game loop and user inputs
    def __init__(self, window, difficulty): # initialses the game's properties
        self.window = window
        self.difficulty = difficulty
        self.grid = {(r, c): Cell(r, c) for r in range(ROWS) for c in range(COLS)}
        self.mines_placed = False  # Ensure mines are placed after first click
        self.running = True
        self.last_time = pygame.time.get_ticks() 
        self.delay = 200


    def handle_flags(self,row,col):
        if (row, col) in self.grid:
            if self.grid[(row, col)].revealed == False:
                self.grid[(row, col)].is_flagged = not(self.grid[(row, col)].is_flagged)
        

    def handle_click(self, pos, button):
        col, row = pos[0] // WIDTH, pos[1] // HEIGHT
        if button == 1:
            if (row, col) in self.grid:
                if not self.mines_placed:
                    self.setup_mines((row, col))  # First click generates mines safely
                    self.mines_placed = True
                self.reveal_cell(self.grid[(row, col)])
        elif button == 3:
            print("flag")
            self.handle_flags(row,col)

    def setup_mines(self, safe_position):
        num_mines = difficulties[self.difficulty]
        available_positions = [pos for pos in self.grid.keys() if pos != safe_position and not self.is_adjacent(pos, safe_position)]
        mine_positions = random.sample(available_positions, num_mines)

        for pos in mine_positions:
            self.grid[pos].state = 'mine'
        for cell in self.grid.values():
            cell.find_area(self.grid)

    def is_adjacent(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) <= 1 and abs(pos1[1] - pos2[1]) <= 1

    def reveal_cell(self, cell):
        if cell.revealed or cell.is_flagged:
            return

        if cell.state == 'mine':
            # Reveal all mines and stop the game
            for c in self.grid.values(): 
                if c.state == 'mine':
                    c.revealed = True
            print("Game Over!")
            self.running = False
            return  # Stop further revealing

        cell.revealed = True

        if cell.state != 'mine' and cell.number == 0:
            if cell.is_flagged: 
                cell.is_flagged = False
            self.reveal_adjacent_cells(cell)

    def check_win(self):
        return all(
            (cell.state == 'mine' and cell.is_flagged) or 
            (cell.state != 'mine' and cell.revealed) 
            for cell in self.grid.values()
        )


    def reveal_adjacent_cells(self, cell):
        queue = [(cell.row, cell.col)]
        visited = set(queue)
        while queue:
            r, c = queue.pop(0)
            current = self.grid[(r, c)]
            current.revealed = True
            if current.number == 0:
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        nr, nc = r + dr, c + dc
                        if (nr, nc) in self.grid and (nr, nc) not in visited:
                            queue.append((nr, nc))
                            visited.add((nr, nc))

    def Run(self):
        current_time = pygame.time.get_ticks()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_click(event.pos,event.button)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_f] and current_time - self.last_time > self.delay:
            mouse_pos = pygame.mouse.get_pos()
            self.handle_click(mouse_pos,3)
            self.last_time = current_time

            
        self.RedrawWin()
        if self.check_win():
            print("you win")
            self.running = False
        
        

    def RedrawWin(self):
        self.window.fill((0, 0, 0))
        for cell in self.grid.values():
            cell.draw(self.window)
        pygame.display.update()

game = Game(window, "medium")

while game.running:
    game.Run()
