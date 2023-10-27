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

ball1 = ball("white",400,400,10)
basic_hole= hole(410,410,12)      

def collision(ball,hole):
    diagonal=(ball.x-hole.x)**2+(ball.y-hole.y)**2  #diagonal to the power of 2
    if diagonal <= (hole.radius+ball.radius)**2:
        ball.color=(random.randint(1,255),random.randint(1,255),random.randint(1,255))
def border_collision(ball):
    if ball.x - ball.radius < 0 or ball.x + ball.radius > resolution_x:
                ball.velocity = (-ball.velocity[0], ball.velocity[1])

    if ball.y - ball.radius < 0 or ball.y + ball1.radius > resolution_y:
                ball.velocity = (ball.velocity[0], -ball.velocity[1])




cosmetics_button = pygame.Rect((resolution_x/3)-180,(resolution_y/2)+40,250,80)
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
text1 = font.render('COSMETICS',True,(255,255,255))
textrect1 = text1.get_rect()
textrect1.center = ((resolution_x/3)-55,(resolution_y/2)+80)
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
#----
pause = True
menu = True
menu2 = False
game = False
costume = False

while True:
    if menu:
        screen.fill("white")
        pygame.draw.rect(screen, "black", cosmetics_button) #COSMETICS
        if cosmetics_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu= False
            costume = True
        pygame.draw.rect(screen, "black", multiplayer_button) #GAME
        screen.blit(text2, textrect2)
        screen.blit(text1, textrect1)
        screen.blit(text, textrect)
        if multiplayer_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu = False
            menu2 = True
    if menu2:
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
    if costume:
        screen.fill("white")
        pygame.draw.rect(screen,"black", getback_button)
        screen.blit(getback, getbackrect)
        if getback_button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            menu = True
            costume = False
    if game:
        
        if pause: 
            time.sleep(0.5)
            pause = False
        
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
        
        ball_angle = math.atan2(pygame.mouse.get_pos()[1]-ball1.y, pygame.mouse.get_pos()[0]-ball1.x)
        
        #print(ball_angle)
        screen.fill("chartreuse3")
        if ball1.moving == False:
            shot_x = current_power*math.cos(ball_angle)
            shot_y = current_power*math.sin(ball_angle)
        if not ball1.moving:
            strana_x=diameter_cur*math.cos(ball_angle)
            strana_y=diameter_cur*math.sin(ball_angle)
            pygame.draw.line(screen,"black",(ball1.x,ball1.y),[ball1.x+strana_x,ball1.y+strana_y],5)
        #power
            pygame.draw.line(screen,"red",(ball1.x,ball1.y),[ball1.x+shot_x*max_power,ball1.y+shot_y*max_power],5)
        

        collision(ball1,basic_hole)
        ball1.draw(screen)
        basic_hole.draw(screen)
        #střelba
        if not ball1.moving and pygame.mouse.get_pressed()[0]:
            ball1.velocity = (shot_x, shot_y)
            ball1.moving = True
            ball1.shots +=1
        #výpis počtu střel
        num=ball1.shots
        shots_text = font.render(str(num),True,(255,255,255))
        shots_rect = shots_text.get_rect()
        screen.blit(shots_text,shots_rect)
        
        
        #tření
        if ball1.moving:
            ball1.velocity= (ball1.velocity[0]*ball1.friction,ball1.velocity[1]*ball1.friction)
        
        #zastavování
        if abs(ball1.velocity[0])<0.1 and abs(ball1.velocity[1])<0.1 and ball1.moving :
                ball1.moving = False
                ball1.velocity = (0,0)
                time.sleep(1)
                increasing_power=True



        #pohyb míčku
        if ball1.moving :
            ball1.x += ball1.velocity[0]
            ball1.y += ball1.velocity[1]
        #odrážení od hran
            border_collision(ball1)
        
    clock.tick(fps)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
