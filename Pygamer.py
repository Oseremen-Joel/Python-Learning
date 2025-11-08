import pygame
pygame.init()

# customising the size of the window
win = pygame.display.set_mode((500,500))
pygame.display.set_caption("First Game")
clock = pygame.time.Clock()
music = pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)

class player(object): # character creator
    def __init__(self,x,y,width,height):
        # character settings, starting co-ordinates, size and speed
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 10
        self.right = False
        self.left = False
        self.isJump = False
        self.jumpCount = 10
        self.offsetW = 0
        self.offsetH = 0
        self.hitbox = (self.x, self.y, self.width + self.offsetW, self.height + self.offsetH) # draws a box around the player (acts as a hitbox)

    def redraw(self,window): # method for redrawing character
        stats = self.getStats()
        
        self.hitbox = (stats[0],stats[1],stats[2] + self.offsetW,stats[3] + self.offsetH)
        pygame.draw.rect(window,(0,0,255),(self.x,self.y,self.width,self.height)) # draws a rectangle on the current surface (in this case the window)
        # with a specified colour and co-ordinates (for starting pos, and size)
        pygame.draw.rect(window,(255,0,0), self.hitbox,2)
    def getStats(self):
        return [self.x,self.y,self.width,self.height]
    def hit(self):
        self.x = 60 # We are resetting the player position
        self.y = 410
        self.walkCount = 0
        font1 = pygame.font.SysFont('comicsans', 100)
        text = font1.render('-5', 1, (255,0,0))
        win.blit(text, (250 - (text.get_width()/2),200))
        pygame.display.update()
        i = 0
        while i < 300:
            pygame.time.delay(10)
            i += 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    i = 301
                    pygame.quit()

class enemy(object):
    def __init__(self,x,y,width,height,end):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.path = [x,end] # defines where the enermy starts and finishes (its path)
        self.vel = 4
        self.offsetW = 0
        self.offsetH = 0
        self.hitbox = (self.x, self.y, self.width + self.offsetW, self.height + self.offsetH)
        self.health = 10
        self.visible = True

    def redraw(self,window): # reloads the enemy, which also allows it to move
        self.move()
        if self.visible:
            stats = self.getStats()
            self.hitbox = (stats[0],stats[1],stats[2] + self.offsetW,stats[3] + self.offsetH)
            pygame.draw.rect(win, (255,0,0), (self.hitbox[0], self.hitbox[1] - 20, 50, 10)) # NEW
            pygame.draw.rect(win, (0,128,0), (self.hitbox[0], self.hitbox[1] - 20, 50 - (5 * (10 - self.health)), 10)) # NEW
            pygame.draw.rect(window,(0,255,255),(self.x,self.y,self.width,self.height))

    def getStats(self):
        return [self.x,self.y,self.width,self.height]
    def hit(self):
        if self.health > 0:
            self.health -= 1
        else:
            self.visible = False
        print("hit") 

    def move(self): # the movement function, when it is called the enemy moves
        if self.vel > 0:  # If we are moving right
            if self.x < self.path[1] + self.vel: # If we have not reached the furthest right point on our path.
                self.x += self.vel
            else: # Change direction and move back the other way
                self.vel = self.vel * -1
                self.x += self.vel
                
        else: # If we are moving left
            if self.x > self.path[0] - self.vel: # If we have not reached the furthest left point on our path
                self.x += self.vel
            else:  # Change direction
                self.vel = self.vel * -1
                self.x += self.vel

class projectile(object): # projectile creator
    def __init__(self,x,y,radius,colour,facing):
        self.x = x 
        self.y = y
        self.radius = radius 
        self.colour = colour
        self.facing = facing
        self.vel = 30 * facing # the speed of the object in a certain direction (velocity)
        

    def redraw(self,window):
        pygame.draw.circle(window,self.colour, (self.x,self.y), self.radius) # redraws the object to the window so it can be seen

    def getPos(self):
        return self.x,self.y


def RedrawGameWin(window): # function for refilling window
    window.fill((0,0,0)) # fills the screen with black to remove any after images
    text = font.render("Score: " + str(score), 1, (255,0,0)) # Arguments are: text, anti-aliasing, color
    win.blit(text, (window.get_width()//2,100))
    
    for bullet in bullets:
        bullet.redraw(window)
    for method in (char1,opp):
        method.redraw(window)
    pygame.display.update() # sort of refreshes the window so we can see any changes made to it

bullets = []
score = 0
facing = 0
shootLoop = 0
score = 0
opp = enemy(50,100,40,60,300)
char1 = player(50,400,40,60) 
font = pygame.font.SysFont("comicsans", 30, True)




run = True

# running the main loop,executes background tasks continuously
while run:
    clock.tick(27) # delays the game (in milliseconds) for the specified amount of time
    
    if char1.hitbox[1] < opp.hitbox[1] + opp.hitbox[3] and char1.hitbox[1] + char1.hitbox[3] > opp.hitbox[1]:
        if char1.hitbox[0] + char1.hitbox[2] > opp.hitbox[0] and char1.hitbox[0] < opp.hitbox[0] + opp.hitbox[2]:
            char1.hit()
            score -= 5

    for event in pygame.event.get(): # loops through a list of keyboard events
        if event.type == pygame.QUIT: # if the red button on the window is clicked 
            run = False # terminates the main loop

    for bullet in bullets:
        if bullet.y - bullet.radius < opp.hitbox[1] + opp.hitbox[3] and bullet.y + bullet.radius > opp.hitbox[1]:
            if bullet.x + bullet.radius > opp.hitbox[0] and bullet.x - bullet.radius < opp.hitbox[0] + opp.hitbox[2]:
                opp.hit()
                score += 1
                bullets.pop(bullets.index(bullet))
        if bullet.x < 500 and bullet.x > 0:
            bullet.x += bullet.vel
        else:
            bullets.pop(bullets.index(bullet))
    

    keys = pygame.key.get_pressed() # gets the current key pressed
    
    if keys[pygame.K_LEFT] and char1.x > char1.vel : # if the keys are left,right,up or down then move the character in that direction by changing the position of the character by its velocity
        char1.x -= char1.vel                            # it also prevents the character from going off screen by making sure the x,y pos is never less than the velocity/ window height
        char1.left = True
        char1.right = False
    if keys[pygame.K_RIGHT] and char1.x < win.get_width() - char1.vel - char1.width:
        char1.x += char1.vel
        char1.right = True
        char1.left = False
    if keys[pygame.K_e] and shootLoop == 0:
        shootLoop += 1
        if char1.left:
            facing = -1
        else:
            facing = 1
        shootLoop -= 1
        if len(bullets) < 5:  
            
            bullets.append(projectile(round(char1.x+char1.width//2), round(char1.y + char1.height//2), 6, (255,0,0), facing)) 
            
    if not(char1.isJump): # Checks is user is not jumping
        if keys[pygame.K_UP] and char1.y > char1.vel:  # Same principles apply for the y coordinate
            char1.y -= char1.vel
            char1.left = True
            char1.right = False
        if keys[pygame.K_DOWN] and char1.y < 500 - char1.height - char1.vel:
            char1.y += char1.vel

        if keys[pygame.K_SPACE]:
            char1.isJump = True
           
           
    else: # runs if the user is jumping
        char1.left = False
        char1.right = False
        if char1.jumpCount >= -10:
            neg = 1
            if char1.jumpCount < 0:
                neg = -1
            char1.y -= (char1.jumpCount **2) * 0.5 * neg
            char1.jumpCount -= 1
        else: # This will execute if our jump is finished
            char1.jumpCount = 10 
            char1.isJump = False
            # Resetting our Variables
        
        
    RedrawGameWin(win) # redraws all the current objects
    
    


pygame.quit() # closes the game (can only happen once the main loop is terminated)

