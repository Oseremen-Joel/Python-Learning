"""import pygame
pygame.init()

# customising the size of the window
win = pygame.display.set_mode((500,500))
pygame.display.set_caption("2048")
clock = pygame.time.Clock()


def RedrawGameWin(window): # function for refilling window
    window.fill((0,0,0)) # fills the screen with black to remove any after images

run = True

# running the main loop,executes background tasks continuously
while run:
    clock.tick(27) # delays the game (in milliseconds) for the specified amount of time
    for event in pygame.event.get(): # loops through a list of keyboard events
        if event.type == pygame.QUIT: # if the red button on the window is clicked 
            run = False # terminates the main loop  
    RedrawGameWin(win) # redraws all the current objects
pygame.quit() # closes the game (can only happen once the main loop is terminated)
"""
import pygame
pygame.init()

pygame.display.set_caption("Ping pong")
clock = pygame.time.Clock()
window = pygame.display.set_mode((800,800))

class player(object):
    def __init__(self,x,y,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.centerY = 0
        self.centerX = 0
        self.vel = 25
        self.hitbox = (self.x, self.y, self.width, self.height)
    def draw(self,win):
        stats = self.getStats()
        self.hitbox = (stats[0],stats[1],stats[2],stats[3])
        shape = pygame.draw.rect(win,(255,255,255),(self.x,self.y,self.width,self.height))
        self.centerY = shape.centery
        self.centerX = shape.centerx
        pygame.draw.rect(win,(255,0,0), self.hitbox,2)

    def getStats(self):
        return [self.x,self.y,self.width,self.height]
    
class Artificial(player):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.vel = 15

    def move(self):
     
        predicted_y = opp.y + (opp.vel2 * 10)  
        predicted_y = max(0, min(predicted_y, window.get_height() - self.height +50))
        paddle_center_y = self.y + self.height // 2

        range = 5
    
        if paddle_center_y < predicted_y - range:
           
            if self.y + self.height < window.get_height() + 10: 
                self.y += self.vel
        elif paddle_center_y > predicted_y + range:
            
            if self.y > 0:  
                self.y -= self.vel

                


class enemy(object):
    def __init__(self,x,y,width,height,endX,endY):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.centerY = 0
        self.centerX = 0
        self.path = [-100,endX,endY] # defines where the enermy starts and finishes (its path)
        self.vel = 15
        self.vel2 = 0
        self.hitbox = (self.x, self.y, self.width, self.height)
       

    def draw(self,win): # reloads the enemy, which also allows it to move
        self.move()
        stats = self.getStats()
        self.hitbox = (stats[0],stats[1],stats[2],stats[3])
        shape = pygame.draw.rect(window,(0,255,255),(self.x,self.y,self.width,self.height))
        self.centerY = shape.centery
        self.centerX = shape.centerx
        pygame.draw.rect(win,(0,255,0), self.hitbox,2)
        
    def getStats(self):
        return [self.x,self.y,self.width,self.height,self.vel2]
    def hit(self,offset):
     
        self.vel = -self.vel 
        self.vel2 = offset    

        
        if self.vel > 0:  
            self.x = char1.x + char1.width + 1
        else:  
            self.x = ai.x - self.width - 1
        
    def move(self): # the movement function, when it is called the enemy moves
        stats = self.getStats()
        global PlayerPoints, AIPoints
        window_centerX = window.get_width()//2
        window_centerY= window.get_height()//2
        if self.x > char1.x - 75  and self.x < ai.x + 75:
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


            if self.vel2 > 0:
                if self.y < self.path[2] + self.vel2:
                    self.y += self.vel2
                
                else:
                    self.vel2 = self.vel2 * -1
                
                    self.y += self.vel2
            else:
                if self.y > 0 - self.vel2: # If we have not reached the furthest left point on our path
                    self.y += self.vel2          
                else:  # Change direction
                    self.vel2 = self.vel2 * -1
                    
                    self.y += self.vel2
        else:
            if self.x <= char1.x - 75:
                PlayerPoints += 1
            elif self.x >= ai.x + 25:
                AIPoints += 1
            self.x = window_centerX
            self.y = window_centerY
            self.vel = self.vel * -1
            self.vel2 = self.vel2 * -1
            self.vel2 = 0
            

    
char1 = player(100,100,20,125)
ai = Artificial(700,700,20,125)
opp = enemy(50,300,20,20,1000,window.get_width()-25)
font = pygame.font.SysFont("arial", 70, True)
PlayerPoints = 0
AIPoints = 0

def RedrawGameWin(win): # function for refilling window
    win.fill((0,0,0)) # fills the screen with black to remove any after images
    pygame.draw.rect(win,(255,255,255),(window.get_width()//2,0,8,800))
    text = font.render(str(AIPoints), 1, (255,0,0)) # Arguments are: text, anti-aliasing, color
    text2 = font.render(str(PlayerPoints), 1, (255,0,0))
    win.blit(text, (win.get_width()//4,100))
    win.blit(text2, (win.get_width() - win.get_width()//4,100))
    
    
    for method in (char1,opp,ai):
        method.draw(win)
    pygame.display.update() # sort of refreshes the window so we can see any changes made to it

run = True

while run:
    clock.tick(27)
    LowerBound = char1.y # the y-coord top of the pong pad
    UpperBound = (char1.centerY - char1.y) + char1.centerY # the y coord of the bottom of the pad
    HitPoint = char1.centerX + (char1.width//2)
    

    LowerBound2 = ai.y
    UpperBound2 = (ai.centerY - ai.y) + ai.centerY
    HitPoint2 = ai.centerX - (ai.width//2) 
   
    if  opp.y > LowerBound and opp.y < UpperBound :
        if opp.x <= HitPoint:
            opp.hit((char1.centerY-opp.centerY)//3)
           
            

    if  opp.y > LowerBound2 and opp.y < UpperBound2 :
        if opp.x >= HitPoint2:
            opp.hit((ai.centerY-opp.centerY)//3)
           
    

    
    ai.move()
    
        


    for event in pygame.event.get(): # loops through a list of keyboard events
        if event.type == pygame.QUIT: # if the red button on the window is clicked 
            run = False # terminates the main loop

    keys = pygame.key.get_pressed()

    #pygame.draw.rect(window,(0,255,255),((window.get_height()//2)-25,(window.get_width()//2)-25,50,50))
    

    if keys[pygame.K_UP] and char1.y > char1.vel:  # Same principles apply for the y coordinate
        char1.y -= char1.vel
       
    if keys[pygame.K_DOWN] and char1.y < window.get_width() - char1.height - char1.vel:
        char1.y += char1.vel
    RedrawGameWin(window)
   