from re import A
import pygame,sys,time,math,random
pygame.init()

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
        self.shots = 0
        self.diameter_cur=100

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)

class hole():
    def __init__(self,x,y,radius):
        self.color= "black"
        self.x=x
        self.y=y
        self.radius= radius
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)

ball1 = ball("white",210,200,10)
ball2 = ball("red",200,200,12)
basic_hole= hole(410,410,12)      

def collision(ball,hole):
    diagonal=(ball.x-hole.x)**2+(ball.y-hole.y)**2  #diagonal to the power of 2
    if diagonal <= (hole.radius+ball.radius)**2:
        ball.color=(random.randint(1,255),random.randint(1,255),random.randint(1,255))

def ballcollision(ball,radius,x,y):
    diagonal=(x-ball.x)**2+(y-ball.y)**2  #diagonal to the power of 2
    if diagonal <= (radius+ball.radius)**2:
        ball2.color=(random.randint(1,255),random.randint(1,255),random.randint(1,255))

def border_collision(ball):
    if ball.x - ball.radius < 0 or ball.x + ball.radius > resolution_x:
                ball.velocity = (-ball.velocity[0], ball.velocity[1])

    if ball.y - ball.radius < 0 or ball.y + ball1.radius > resolution_y:
                ball.velocity = (ball.velocity[0], -ball.velocity[1])
class button:
    def __init__(self,x,y,side_a,side_b,text,t_color):
        self.x=x
        self.y=y
        self.side_a=side_a
        self.side_b=side_b
        self.text=text
        self.t_color=t_color

def blackbutton(button,font,a,b):
    text = font.render(button.text,True,(button.t_color))
    textrect = text.get_rect()
    textrect.center = (button.x+button.side_a/2),(button.y+button.side_b/2)
        
    button=(button.x,button.y,button.side_a,button.side_b)
    pygame.draw.rect(screen,"black" , button)
    screen.blit(text, textrect)
    rect= pygame.Rect(button)
    if rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        a[0]= not a[0]
        b[0]= not b[0]
class cube:
    def __init__(self,x,y,color,heigth,width):
        
        self.x=x
        self.y=y
        self.color=color
        self.width=width
        self.height=heigth
def movement(ball):
            
    ball_angle = math.atan2(pygame.mouse.get_pos()[1]-ball.y, pygame.mouse.get_pos()[0]-ball.x)
            

        
    if ball.moving == False:
        shot_x = current_power*math.cos(ball_angle)
        shot_y = current_power*math.sin(ball_angle)
    if not ball.moving:
        strana_x=ball.diameter_cur*math.cos(ball_angle)
        strana_y=ball.diameter_cur*math.sin(ball_angle)
        pygame.draw.line(screen,"black",(ball.x,ball.y),[ball.x+strana_x,ball.y+strana_y],5)
        pygame.draw.line(screen,"red",(ball.x,ball.y),[ball.x+shot_x*max_power,ball.y+shot_y*max_power],5)
            

            

    if not ball.moving and pygame.mouse.get_pressed()[0]:
        ball.velocity = (shot_x, shot_y)
        ball.moving = True
        ball.shots +=1

    
            
            
       
    if ball.moving:
        ball.velocity= (ball.velocity[0]*ball.friction,ball.velocity[1]*ball.friction)
        ball.x += ball.velocity[0]
        ball.y += ball.velocity[1]


        if abs(ball.velocity[0])<0.1 and abs(ball.velocity[1])<0.1 and ball.moving :
            ball.moving = False
            ball.velocity = (0,0)
            time.sleep(1)
            increasing_power=True
    
        
#---- CUBE
cube1= cube(100,50,"black",30,20)
cube2= cube(200,50,"Black",30,20)
cube3= cube(300,50,"Black",30,20)
#----
cosmetics_button = button((resolution_x/3)-180,(resolution_y/2)+40,250,80,"COSMETICS","white")

multiplayer_button = pygame.Rect((resolution_x/3)+200,(resolution_y/2)+40,250,80)
#---- MENU_2
players1_button = pygame.Rect((resolution_x/2)-125,(resolution_y/2)+250,250,80)
players2_button = pygame.Rect((resolution_x/2)-125,(resolution_y/2)-300,250,80)
players3_button = pygame.Rect((resolution_x/2)-125,(resolution_y/2)-200,250,80)
players4_button = pygame.Rect((resolution_x/2)-125,(resolution_y/2)-100,250,80)
getback_button = pygame.Rect((resolution_x/2)+200,(resolution_y/2)+300,150,60)
#---- 
font = pygame.font.SysFont('',40,italic=False,bold=False)
font2 = pygame.font.SysFont('',100,italic=False,bold=True)
font3 = pygame.font.SysFont('',70, italic = False, bold = False)
#---
text = font2.render('GIGAGOLF',True,("Black"))
textrect = text.get_rect()
textrect.center = ((resolution_x/2),(resolution_y/2)-200)
sectext = font3.render('CHOOSE YOUR GAMING MODE',True,("Black"))
sectextrect = sectext.get_rect()
sectextrect.center = ((resolution_x/2),(resolution_y/2)+120)
#---
getback = font.render('BACK',True,(255,255,255))
getbackrect = getback.get_rect()
getbackrect.center = ((resolution_x/2)+275,(resolution_y/2)+332)
#---

text2 = font.render('PLAY',True,(255,255,255))
textrect2 = text2.get_rect()
textrect2.center = ((resolution_x/3)+325,(resolution_y/2)+80)
#---
player1 = font.render('1 PLAYER',True,(255,255,255))
textrect3 = player1.get_rect()
textrect3.center = ((resolution_x/2),(resolution_y/2)+290)
player2 = font.render('2 PLAYER',True,(255,255,255))
textrect4 = player2.get_rect()
textrect4.center = ((resolution_x/2),(resolution_y/2)-260)
player3 = font.render('3 PLAYER',True,(255,255,255))
textrect5 = player3.get_rect()
textrect5.center = ((resolution_x/2),(resolution_y/2)-160)
player4 = font.render('4 PLAYER',True,(255,255,255))
textrect6 = player4.get_rect()
textrect6.center = ((resolution_x/2),(resolution_y/2)-60)
#----
Player1Button = button((resolution_x/2)+100,(resolution_y/2)-250,250,40,"Player 1 Color","White")
Player2Button = button((resolution_x/2)+100,(resolution_y/2)-250,250,40,"Player 2 Color","White")
Player3Button = button((resolution_x/2)+100,(resolution_y/2)-250,250,40,"Player 3 Color","White")
Player4Button = button((resolution_x/2)+100,(resolution_y/2)-250,250,40,"Player 4 Color","White")
#----

fps=140
clock=pygame.time.Clock()
min_power = 1
max_power = 10
current_power = min_power
power_increment = 0.05
increasing_power = True

#----
pause = [False]
menu = [True]
menu2 = [False]
game = [False]
costume = [False]
player1color = [False]

while True:
    if menu[0]:
        #print(menu[0])
        screen.fill("white")
        blackbutton(cosmetics_button,font,menu,costume) #COSMETICS

        pygame.draw.rect(screen, "black", multiplayer_button) #GAME
        screen.blit(text2, textrect2)
    
        screen.blit(text, textrect)
        if multiplayer_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu[0] = False
            menu2[0] = True
    if menu2[0]:
        screen.fill("white")
        pygame.draw.rect(screen, "black", players1_button)
        if players1_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
        pygame.draw.rect(screen, "black", players2_button)
        if players2_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
        pygame.draw.rect(screen, "black", players3_button)
        if players3_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
        pygame.draw.rect(screen,"black", getback_button)
        if getback_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu = True
            menu2 = False
        pygame.draw.rect(screen, "black", players4_button)
        screen.blit(player1, textrect3)
        screen.blit(player2, textrect4)
        screen.blit(player3, textrect5)
        screen.blit(player4, textrect6)
        screen.blit(sectext,sectextrect)
        screen.blit(getback, getbackrect)
        if players4_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu2 = False
            game = True
    if costume[0]:
        screen.fill("white")
        pygame.draw.rect(screen,"black", getback_button)
        screen.blit(getback, getbackrect)
        if getback_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu = True
            costume = False
        if player1color:
            pygame.draw.rect(screen,"red",pygame.Rect(97,100,10,605))
            pygame.draw.rect(screen,"green",pygame.Rect(197,100,10,605))
            pygame.draw.rect(screen,"blue",pygame.Rect(297,100,10,605))

            pygame.draw.rect(screen,cube1.color, pygame.Rect(cube1.x-cube1.width/1.5,cube1.y,cube1.height,cube1.width))
            pygame.draw.rect(screen,cube1.color, pygame.Rect(cube2.x-cube2.width/1.5,cube2.y,cube2.height,cube2.width))
            pygame.draw.rect(screen,cube1.color, pygame.Rect(cube3.x-cube3.width/1.5,cube3.y,cube3.height,cube3.width))
    
            pygame.draw.rect(screen,ball1.color, pygame.Rect(500,300,250,250))
            
    
    
            if pygame.mouse.get_pressed()[0] and cube1.x-cube1.width/1.5<pygame.mouse.get_pos()[0]<cube1.x+cube1.width:
                cube1.y= pygame.mouse.get_pos()[1]
            if cube1.y>700-cube1.height/2:
                cube1.y=700-cube1.height/2
            if cube1.y<100:
                cube1.y=100
            
            if pygame.mouse.get_pressed()[0] and cube2.x-cube2.width/1.5<pygame.mouse.get_pos()[0]<cube2.x+cube2.width:
                cube2.y= pygame.mouse.get_pos()[1]
            if cube2.y>700-cube2.height/2:
                cube2.y=700-cube1.height/2
            if cube2.y<100:
                cube2.y=100
        
            if pygame.mouse.get_pressed()[0] and cube3.x-cube3.width/1.5<pygame.mouse.get_pos()[0]<cube3.x+cube3.width:
                cube3.y= pygame.mouse.get_pos()[1]
            if cube3.y>700-cube3.height/2:
                cube3.y=700-cube3.height/2
            if cube3.y<100:
                cube3.y=100
        
        
            color_r=(cube1.y-100)/(600/255)
            color_g=(cube2.y-100)/(600/255)
            color_b=(cube3.y-100)/(600/255)
            ball1.color=(color_r,color_g,color_b)

    if game[0]:
        if pause: 
            time.sleep(0.5)
            pause = False
        
        else:
            #pygame.draw.line(screen,"black",(ball1.x,ball1.y),[ball1.shot_x,ball1.shot_y],5)
            right_mouse_pressed = pygame.mouse.get_pressed()[2]
            if right_mouse_pressed and not ball1.moving:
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
            screen.fill("chartreuse3")
            
            #odrážení od hran
            border_collision(ball1)
            movement(ball1)
            border_collision(ball2)
            movement(ball2)
            ballcollision(ball1,ball2.radius,ball2.x,ball2.y)
            collision(ball1,basic_hole)
            ball1.draw(screen)
            ball2.draw(screen)

            basic_hole.draw(screen)

    clock.tick(fps)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
