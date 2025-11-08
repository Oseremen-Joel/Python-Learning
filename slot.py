import pygame, random, pygame.freetype,time

pygame.init()

pygame.display.set_caption("Slot machine")
clock = pygame.time.Clock()
window = pygame.display.set_mode((500, 300))

gapH = 50
gapV = 50
Reelnum = 3
font = pygame.font.SysFont('Segoe UI Emoji', 30)

width = (window.get_width() - (4 * gapH)) // Reelnum  # 200
height = window.get_height() - (2 * gapV)  # 600

reels = []
symbols = ['7', '🍒', '🍋', '🍊', '🍉']

class Reels(object):
    def __init__(self, x, y, width, height, colour, num):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour
        self.num = num
        self.fruits = [random.choice(symbols) for i in range(10)]  # 10 symbols per reel
        
    def Draw(self, win):
        """Draw the background of the reel (the rectangle)."""
        pygame.draw.rect(win, self.colour, (self.x, self.y, self.width, self.height),2)
        
    def spin(self, speed=1):
        """Move the first symbol to the bottom to simulate a spin."""
        for _ in range(speed):  # Rotate 'speed' times per frame
            self.fruits.append(self.fruits.pop(0))  # Rotate the fruit list
def InitDrawBG(win):
    win.fill((0, 0, 0))  # Fill the background with black
    for reel in reels:
        reel.Draw(win)
        # Draw the symbols in the center of the reel, starting from the top
        symbol_height = 50  # Height of each symbol (adjustable)
        for idx, fruit in enumerate(reel.fruits):
            surface = font.render(fruit, 1, (255, 0, 0))
            centerx = reel.x + (reel.width // 2)
            centery = reel.y + gapV + (idx * symbol_height)  # Start from the top and space out symbols

            # Only draw the symbol if it's within the reel's vertical bounds
            if centery >= reel.y + gapV and centery <= reel.y + reel.height - gapV:
                text_width = surface.get_width()
                text_height = surface.get_height()

                # Make sure the text is centered horizontally in the reel
                win.blit(surface, (centerx - text_width // 2, centery - text_height // 2))
    
    pygame.display.update()

def ShowSpin(win):
    win.fill((0, 0, 0))  # Clear the screen
    for reel in reels:
        reel.Draw(win)
        # Draw the symbols in the center of the reel, starting from the top
        symbol_height = 40  # Height of each symbol (adjustable)
        for idx, fruit in enumerate(reel.fruits):
            surface = font.render(fruit, 1, (255, 0, 255))
            centerx = reel.x + (reel.width // 2)
            centery = reel.y + gapV + (idx * symbol_height)  # Start from the top and space out symbols

            # Only draw the symbol if it's within the reel's vertical bounds
            if centery >= reel.y + gapV and centery <= reel.y + reel.height - gapV:
                text_width = surface.get_width()
                text_height = surface.get_height()

                # Make sure the text is centered horizontally in the reel
                win.blit(surface, (centerx - text_width // 2, centery - text_height // 2))
    
    pygame.display.update()

# Create the reels
for i in range(Reelnum):
    reel = Reels((width + gapH) * i + gapH, gapV, width, window.get_height() - (gapV * 2), (255, 162, 0), i + 1)
    reels.append(reel)

run = True
spin_speed = 10  # Starting spin speed
max_speed = 30
min_speed = 1
rate = 1

# Use pygame time to control spin timing independently of the frame rate
last_spin_time = pygame.time.get_ticks()  # Time when the spin started
spin_duration = 3000  # Duration of the spin in milliseconds (3 seconds)

while run:
    current_time = pygame.time.get_ticks()  # Get the current time in milliseconds
    clock.tick(spin_speed)  # Limit to 60 FPS for smooth rendering

    for event in pygame.event.get():  # loops through a list of keyboard events
        if event.type == pygame.QUIT:  # if the red button on the window is clicked 
            run = False  # terminates the main loop

    # Start the spin and continue to rotate symbols
    print(spin_speed)
    if current_time - last_spin_time < spin_duration//2:
        spin_speed = min(max_speed, spin_speed + rate)
    else:
        spin_speed = max(min_speed, spin_speed - rate)

    if current_time - last_spin_time < spin_duration:  # If within spin duration
        for reel in reels:
            reel.spin(speed=spin_speed)  # Rotate with the current speed

        # Gradually decrease the speed to simulate deceleration
          # Slow down the spin gradually

    # If spin duration is over, stop spinning
    else:
        print("Spin finished!")
        for i,reel in enumerate(reels):
            print(f"{i}: {reel.fruits}")
        # Reset or do something else (like displaying a result)
        
    

        time.sleep(3)
    # Display the spin animation
        last_spin_time = pygame.time.get_ticks()
    ShowSpin(window)
