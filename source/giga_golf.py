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


min_power = 20
max_power = 140
current_power = min_power
power_increment = 0.05
increasing_power = True

rect_width = 250
rect_height = 50
rect_x = resolution_x - rect_width
rect_y = 750





while True:
    red = (255, 0, 0)
    if menu:
        screen.fill("white")


        pygame.draw.rect(screen, "black", start_button)
        if start_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu= False 
            game = True
    
    
    
    
    
    
    if game:
        
        
        
         #pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.shot_x,ball.shot_y],5)
        
        
        
        right_mouse_pressed = pygame.mouse.get_pressed()[2]
        if right_mouse_pressed:
                if increasing_power:
                    current_power += power_increment
                    #print(current_power)
                    if current_power >= max_power:
                        increasing_power = False
                    
        elif current_power > 20:
            current_power -= power_increment
            increasing_power = True
            #print(current_power)
            if current_power <= min_power:
                increasing_power = True
        
        
        
        ball_angle = math.atan2(pygame.mouse.get_pos()[0]-ball.y, pygame.mouse.get_pos()[1]-ball.x)
        a=100*math.cos(ball_angle)
        b=100*math.sin(ball_angle)
        shot_y=3*current_power*math.cos(ball_angle)
        shot_x=3*current_power*math.sin(ball_angle)
        
        #print(ball_angle)
        screen.fill("chartreuse3")
        
        
        
        pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.x+b,ball.y+a],5)
        ball.draw(screen)
        pygame.draw.line(screen,"white",(ball.x,ball.y),[ball.x+shot_x,ball.y+shot_y],5) 
        #střelba
        
        #ball.x = ball.x + 1
        #ball.y = ball.y + 1
        
        #power
        pygame.draw.rect(screen, "white", (rect_x, rect_y, rect_width, rect_height))   
        procenta_vyplneni = (current_power - min_power) / (max_power - min_power)
        sirka_vyplneni = int(rect_width * procenta_vyplneni)
        pygame.draw.rect(screen, red, (rect_x + rect_width - sirka_vyplneni, rect_y, sirka_vyplneni, rect_height))

        ball.x = ball.x + 1


        if ball.x == max(0, min(ball.x, resolution_x)):
            print("giashdbfojsdhbgf")
        ball.y = max(0, min(ball.y, resolution_y))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
