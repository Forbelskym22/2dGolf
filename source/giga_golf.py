from re import A
import pygame,sys,time,math
resolution= resolution_x,resolution_y = 800, 800
screen = pygame.display.set_mode(resolution)
class ball():
    def __init__(self, color,x,y, radius):
        self.radius = radius
        self.color = color
        self.x= x
        self.y= y
    def draw(self, surface):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)
menu=True
game=False
start_button= pygame.Rect((resolution_x/2)-125,(resolution_y/2)-40,250,80)
ball = ball("white",400,400,10)
while True:
    if menu:
        screen.fill("white")
        

        pygame.draw.rect(screen, "black", start_button)
        if start_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu= False 
            game = True
    
    
    
    
    
    
    if game:
        ball_angle = math.atan2(pygame.mouse.get_pos()[0]-ball.y, pygame.mouse.get_pos()[1]-ball.x)
        a=100*math.cos(ball_angle)
        b=100*math.sin(ball_angle)
        print(ball_angle)
        screen.fill("chartreuse3")
        pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.x+b,ball.y+a],5)
        ball.draw(screen)
        
    
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
