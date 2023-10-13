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
        self.friction = 0.99
        self.velocity = (0,0)
        self.moving = False
        

    def draw(self, surface):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)


pause = True
menu=False
menu2 = False
game=True
start_button = pygame.Rect((resolution_x/3)-180,(resolution_y/2)+40,250,80)
multiplayer_button = pygame.Rect((resolution_x/3)+200,(resolution_y/2)+40,250,80)
players2_button = pygame.Rect((resolution_x/2)-350,(resolution_y/2)+40,200,80)
players3_button = pygame.Rect((resolution_x/2)-100,(resolution_y/2)+40,200,80)
players4_button = pygame.Rect((resolution_x/2)+150,(resolution_y/2)+40,200,80)



ball = ball("white",400,400,10)
fps=140
clock=pygame.time.Clock()
min_power = 1
max_power = 10
current_power = min_power
power_increment = 0.05
increasing_power = True
diameter_cur=100
rect_width = 250
rect_height = 50
rect_x = resolution_x - rect_width
rect_y = 750





while True:
    red = (255, 0, 0)
    if menu:
        screen.fill("white")


        pygame.draw.rect(screen, "black", start_button)
        screen.blit(text1, (resolution_x/2)-350,(resolution_y/2)+40)
        if start_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu= False
            game = True
        pygame.draw.rect(screen, "black", multiplayer_button)
        if multiplayer_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu = False
            menu2 = True

    if menu2:
        screen.fill("blue")
        
        pygame.draw.rect(screen, "black", players2_button)
        if players2_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
        pygame.draw.rect(screen, "black", players3_button)
        if players3_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
        pygame.draw.rect(screen, "black", players4_button)
        if players4_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
    
    if game:
        
        if pause: 
            time.sleep(0.5)
            pause = False
        
         #pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.shot_x,ball.shot_y],5)
        
        
        
        right_mouse_pressed = pygame.mouse.get_pressed()[2]
        if right_mouse_pressed and not ball.moving:
                if increasing_power:
                    current_power += power_increment
                    #print(current_power)
                    if current_power >= max_power:
                        increasing_power = False
                    
        elif current_power > min_power:
            current_power -= power_increment
            increasing_power = True
            #print(current_power)
            if current_power <= min_power:
                increasing_power = True
        
        
        
        ball_angle = math.atan2(pygame.mouse.get_pos()[0]-ball.y, pygame.mouse.get_pos()[1]-ball.x)
        
        
        #print(ball_angle)
        screen.fill("chartreuse3")
        if ball.moving == False:
            shot_x = current_power*math.cos(ball_angle)
            shot_y = current_power*math.sin(ball_angle)
        if not ball.moving:
            a=diameter_cur*math.cos(ball_angle)
            b=diameter_cur*math.sin(ball_angle)
            pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.x+b,ball.y+a],5)
            pygame.draw.line(screen,"red",(ball.x,ball.y),[ball.x+diameter_cur,ball.y+diameter_cur],5)
        ball.draw(screen)
        pygame.draw.line(screen,"white",(ball.x,ball.y),[ball.x+shot_x,ball.y+shot_y],5)

        #střelba
        if pygame.mouse.get_pressed()[0]:
            ball.velocity = (shot_x, shot_y)
            ball.moving = True
        #tření
        if ball.moving:
            ball.velocity= (ball.velocity[0]*ball.friction,ball.velocity[1]*ball.friction)
        
        #zastavování
        if abs(ball.velocity[0])<0.1 and abs(ball.velocity[1])<0.1 and ball.moving :
                ball.moving = False
                ball.velocity = (0,0)
                time.sleep(1)
                increasing_power=True



        #odrážení od hran
        if ball.moving == True:
            ball.x += ball.velocity[0]
            ball.y += ball.velocity[1]
            if ball.x - ball.radius < 0 or ball.x + ball.radius > resolution_x:
                ball.velocity = (-ball.velocity[0], ball.velocity[1])

            if ball.y - ball.radius < 0 or ball.y + ball.radius > resolution_y:
                ball.velocity = (ball.velocity[0], -ball.velocity[1])
        
        #power
        pygame.draw.rect(screen, "white", (rect_x, rect_y, rect_width, rect_height))   
        procenta_vyplneni = (current_power - min_power) / (max_power - min_power)
        sirka_vyplneni = int(rect_width * procenta_vyplneni)
        pygame.draw.rect(screen, red, (rect_x + rect_width - sirka_vyplneni, rect_y, sirka_vyplneni, rect_height))

        

    clock.tick(fps)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
