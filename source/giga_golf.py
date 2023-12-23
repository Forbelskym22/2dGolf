from re import A
import pygame,sys,time,math,random
pygame.init()

class ball():
    def __init__(self, color,x,y, radius,turn, finish,shot):
        self.radius = radius
        self.color = color
        self.x= x
        self.y= y
        self.slowfriction=0.90
        self.normalfriction=0.99
        self.friction = 0.99
        self.velocity_x = 0
        self.velocity_y = 0
        self.moving = False
        self.shots = 0
        self.destroyed=0
        self.placement=0
        self.diameter_cur=100
        self.hitbox=False
        self.collision_tolerance=10
        self.turn=turn
        self.finish= finish
        self.shot=shot


    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)



ball1 = ball("white",350,736,12,1,0,0)
ball2 = ball("aqua",375,736,12,0,0,0)
ball3 = ball("red",400,736,12,0,0,0)
ball4 = ball("orange",425,736,12,0,0,0)
ball_list= [ball1,ball2,ball3,ball4]
ball_shots= [ball1.shots,ball2.shots,ball3.shots,ball4.shots]
ball_placement= [ball1.placement,ball2.placement,ball3.placement,ball4.placement]

def shot(ball):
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
        ball.shot=1
        ball.velocity_x = shot_x
        ball.velocity_y= shot_y
        ball.moving = True
        ball.shots +=1  
    
    
        
        


def movement(ball):
    if abs(ball.velocity_x)>0.1 or abs(ball.velocity_y) > 0.1:       
        ball.moving=True
       
    if ball.moving:
        ball.velocity_x= ball.velocity_x*ball.friction 
        ball.velocity_y= ball.velocity_y*ball.friction
        ball.x += ball.velocity_x
        ball.y += ball.velocity_y
    if abs(ball.velocity_x)<0.1 and abs(ball.velocity_y)<0.1 :
        ball.moving = False
        ball.velocity_x=0
        ball.velocity_y=0
        increasing_power=True
        return 1
    elif abs(ball.velocity_x)>0.1 and abs(ball.velocity_y)>0.1:
        return 0
    


def ballcollision(ball,ball1):
    diagonal=math.sqrt((ball.x - ball1.x)**2 + (ball.y - ball1.y)**2) 
    if diagonal <= (ball.radius+ball1.radius):

        angle = math.atan2(ball1.y - ball.y, ball1.x - ball.x)

    
        r_vex = ball1.velocity_x - ball.velocity_x
        r_vey = ball1.velocity_y - ball.velocity_y
        product = (r_vex * math.cos(angle)) + (r_vey * math.sin(angle))
        

        ball.velocity_x += product * math.cos(angle)
        ball.velocity_y += product * math.sin(angle)
        ball1.velocity_x -= product * math.cos(angle)
        ball1.velocity_y -= product * math.sin(angle)
        
        overlap = ball.radius + ball1.radius - diagonal
        ball.x -= overlap * math.cos(angle) * 0.5
        ball.y -= overlap * math.sin(angle) * 0.5
        ball1.x += overlap * math.cos(angle) * 0.5
        ball1.y += overlap * math.sin(angle) * 0.5


def border_collision(ball):
    if ball.x - ball.radius < 0 or ball.x + ball.radius > resolution_x:
        ball.velocity_x= -ball.velocity_x
        if ball.x < 0+ ball.radius:
             ball.x= 0+ball.radius
        elif resolution_x-ball.radius< ball.x:
            ball.x= resolution_x-ball.radius        


    if ball.y - ball.radius < 0 or ball.y + ball.radius > resolution_y:
        ball.velocity_y =  -ball.velocity_y
        if ball.y < 0:
             ball.y= 0+ball.radius
        elif resolution_y< ball.y:
            ball.y= resolution_y-ball.radius
class button:
    def __init__(self,x,y,side_a,side_b,text,t_color):
        self.x=x
        self.y=y
        self.side_a=side_a
        self.side_b=side_b
        self.text=text
        self.t_color=t_color

def blackbutton(button,font,a,b,c):
    text = font.render(button.text,True,(button.t_color))
    textrect = text.get_rect()
    textrect.center = (button.x+button.side_a/2),(button.y+button.side_b/2)
        
    button=(button.x,button.y,button.side_a,button.side_b)
    pygame.draw.rect(screen,"black",button)
    screen.blit(text, textrect)
    rect= pygame.Rect(button)
    if rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        a[0]= not a[0]
        b[0]= not b[0]
        c[0]= not c[0]
        time.sleep(0.1)
def whitebuttonlil(button,font):
    text = font.render(button.text,True,(button.t_color))
    textrect = text.get_rect()
    textrect.center = (button.x+button.side_a/2),(button.y+button.side_b/2)
        
    button=(button.x,button.y,button.side_a,button.side_b)
    pygame.draw.rect(screen,"white",button)
    screen.blit(text, textrect)
    rect= pygame.Rect(button)

def whitebutton(button,font):
    text = font.render(button.text,True,(button.t_color))
    textrect = text.get_rect()
    textrect.center = (button.x),(button.y)
        
    button=(button.x,button.y,button.side_a,button.side_b)
    pygame.draw.rect(screen,"white",button)
    screen.blit(text, textrect)
    rect= pygame.Rect(button)

def greybutton(button,font):
    text = font.render(button.text,True,(button.t_color))
    textrect = text.get_rect()
    textrect.center = (button.x+button.side_a/2),(button.y+button.side_b/2)
        
    button=(button.x,button.y,button.side_a,button.side_b)
    pygame.draw.rect(screen,"grey42",button)
    screen.blit(text, textrect)
    rect= pygame.Rect(button)
    
class cube:
    def __init__(self,x,y,color,heigth,width):
        
        self.x=x
        self.y=y
        self.color=color
        self.width=width
        self.height=heigth


level1_map= [
"XXXXXXXXXXXXX",
"XXXXX H XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX",
"XXXXX   XXXXX", #13
"XXXXXXXXXXXXX", #12
]

level2_map= [
"XXXXXXXXXXXXX",
"XX   XXX H XX",
"XX   XXX   XX",
"XXOOOXXX   XX",
"XX   XXX   XX",
"XX   XXX   XX",
"XX   XXX   XX",
"XX   XXX   XX",
"XX   XXX   XX",
"XX   XXX   XX",
"XXS S S S SXX",
"XX S S S S XX",
"XXXXXXXXXXXXXX",
]


level3_map= [
"XXXXXXXXXXXXX",
"X           X",
"XOOO   OOO  X",
"X           X",
"X   OOO   OOX",
"XOOO   OOO  X",
"X   OOO   OOX",
"X           X",
"X           X",
"X   OOO  XXXX",    
"X         SSX",
"X         SHX",
"XXXXXXXXXXXXX",
]




tile_size=64
resolution= resolution_x,resolution_y =  832,len(level1_map)*tile_size
screen = pygame.display.set_mode(resolution)





class hole():
    def __init__(self,x,y):
        self.color= "black"
        self.x=x
        self.y=y
        self.radius= 12
        self.tolerance= 6
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)

class start():
    def __init__(self,x,y):
        self.color= "black"
        self.x=x
        self.y=y
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x,self.y), self.radius)





class Tile(pygame.sprite.Sprite):
    def __init__(self,pos,size):
        super().__init__()
        self.image= pygame.Surface((size,size))
        self.image.fill("grey")
        self.rect= self.image.get_rect(topleft=pos)

class interactive_Tile(pygame.sprite.Sprite):
    def __init__(self,pos,size):
        super().__init__()
        self.image= pygame.Surface((size,size))
        self.image.fill("grey")
        self.rect= self.image.get_rect(topleft=pos)
class sand_Tile(pygame.sprite.Sprite):
    def __init__(self,pos,size,effect):
        super().__init__()
        self.image= pygame.Surface((size,size))
        self.image.fill("yellow")
        self.rect= self.image.get_rect(topleft=pos)
        self.effect= effect


class Level:
    def __init__(self,level_data,surface,finished,ball1_pos,ball2_pos,ball3_pos,ball4_pos):
        
        self.surface=surface
        self.setup_level(level_data)
        self.finished=finished

    #základní souřadnice míčků
        self.ball1x=ball1_pos[0]
        self.ball1y=ball1_pos[1]
        self.ball2x=ball2_pos[0]
        self.ball2y=ball2_pos[1]
        self.ball3x=ball3_pos[0]
        self.ball3y=ball3_pos[1]
        self.ball4x=ball4_pos[0]
        self.ball4y=ball4_pos[1]








    def setup_level(self,layout):
        self.tiles=pygame.sprite.Group()
        self.interactive_tiles=pygame.sprite.Group()
        self.sand_tiles= pygame.sprite.Group()
        for row_indx,row in enumerate(layout):
            for col_indx,coll in enumerate(row):
                if coll=="X":
                    x=col_indx*tile_size
                    y=row_indx*tile_size
                    tile=Tile((x,y), tile_size)
                    self.tiles.add(tile)
                elif coll=="O" :
                    x=col_indx*tile_size
                    y=row_indx*tile_size
                    interactive_tile=interactive_Tile((x,y), tile_size)
                    self.interactive_tiles.add(interactive_tile)
                elif coll=="S":
                    x=col_indx*tile_size
                    y=row_indx*tile_size
                    sand_tile=sand_Tile((x,y), tile_size,2)
                    self.sand_tiles.add(sand_tile)
                elif coll=="H":
                    x=(col_indx*tile_size)+tile_size/2
                    y=(row_indx*tile_size)+tile_size/2
                    self.normal_hole= hole(x,y)
                elif coll=="Z":
                    x=(col_indx*tile_size)+tile_size
                    y=(row_indx*tile_size)+tile_size


    def hole_collision(self,ball):
        diagonal=(ball.x-self.normal_hole.x)**2+(ball.y-self.normal_hole.y)**2

        if diagonal <= ((self.normal_hole.radius-self.normal_hole.tolerance)+(ball.radius-self.normal_hole.tolerance))**2:
            ball.finish=1
            ball.velocity_x=0
            ball.velocity_y=0
            ball.moving=False

    def collision_staticblock(self,ball):
        ball_rect= pygame.Rect(ball.x-ball.radius,ball.y-ball.radius,ball.radius*2,ball.radius*2)
        if ball.hitbox:
            pygame.draw.rect(screen, "red", ball_rect)
        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(ball_rect):
                
                if abs(sprite.rect.left - ball_rect.right)<ball.collision_tolerance :
                    ball.x=sprite.rect.left-ball.radius
                    ball.velocity_x*=-1
                elif abs(sprite.rect.right - ball_rect.left)<ball.collision_tolerance :
                    ball.x=sprite.rect.right+ball.radius
                    ball.velocity_x*=-1  
                elif abs(sprite.rect.top - ball_rect.bottom)<ball.collision_tolerance :
                    ball.y=sprite.rect.top-ball.radius
                    ball.velocity_y*=-1
                elif abs(sprite.rect.bottom - ball_rect.top)<ball.collision_tolerance :
                    ball.y=sprite.rect.bottom+ball.radius
                    ball.velocity_y*=-1  

    

    def collision_dynamicblock(self,ball):
        ball_rect= pygame.Rect(ball.x-ball.radius,ball.y-ball.radius,ball.radius*2,ball.radius*2)
        for sprite in self.interactive_tiles.sprites():
            if sprite.rect.colliderect(ball_rect):
                ball.destroyed+=1


                if abs(sprite.rect.left - ball_rect.right)<ball.collision_tolerance :
                    ball.x=sprite.rect.left-ball.radius
                    ball.velocity_x*=-1
                    self.interactive_tiles.remove(sprite)


                elif abs(sprite.rect.right - ball_rect.left)<ball.collision_tolerance :
                    ball.x=sprite.rect.right+ball.radius
                    ball.velocity_x*=-1  
                    self.interactive_tiles.remove(sprite)

                elif abs(sprite.rect.top - ball_rect.bottom)<ball.collision_tolerance :
                    ball.y=sprite.rect.top-ball.radius
                    ball.velocity_y*=-1
                    self.interactive_tiles.remove(sprite)

                elif abs(sprite.rect.bottom - ball_rect.top)<ball.collision_tolerance :
                    ball.y=sprite.rect.bottom+ball.radius
                    ball.velocity_y*=-1 
                    self.interactive_tiles.remove(sprite)

                


    def sand_collision(self, ball):
        ball_rect = pygame.Rect(ball.x - ball.radius, ball.y - ball.radius, ball.radius * 2, ball.radius * 2)
        ball.friction = ball.normalfriction

        for sprite in self.sand_tiles.sprites():
            if sprite.rect.colliderect(ball_rect):
                ball.friction = ball.slowfriction
                break



    def run(self,ball_list):
        num=len(ball_list)
        for i in range(num):
            self.collision_staticblock(ball_list[i])
            self.collision_dynamicblock(ball_list[i])
            self.sand_collision(ball_list[i])
            self.hole_collision(ball_list[i])
        
        self.tiles.draw(self.surface)
        self.interactive_tiles.draw(self.surface)
        self.sand_tiles.draw(self.surface)
        self.normal_hole.draw(screen)



        
#---- LEVELS

level1= Level(level1_map,screen,False,(350,736),(375,736),(400,736),(425,736))
level2= Level(level2_map,screen,False,(160,96),(185,96),(210,96),(235,96))
level3= Level(level3_map,screen,False,(600,96),(640,96),(680,96),(720,96))
level_list= [level1,level2,level3]

#---- CUBE
cube1= cube(100,50,"black",30,20)
cube2= cube(200,50,"Black",30,20)
cube3= cube(300,50,"Black",30,20)
cube4= cube(100,50,"black",30,20)
cube5= cube(200,50,"Black",30,20)
cube6= cube(300,50,"Black",30,20)
cube7= cube(100,50,"black",30,20)
cube8= cube(200,50,"Black",30,20)
cube9= cube(300,50,"Black",30,20)
cube10= cube(100,50,"black",30,20)
cube11= cube(200,50,"Black",30,20)
cube12= cube(300,50,"Black",30,20)

#---- FONTS
font = pygame.font.SysFont('',40,italic=False,bold=False)
font1 = pygame.font.SysFont('',30,italic=False,bold=False)
font2 = pygame.font.SysFont('',100,italic=False,bold=True)
font3 = pygame.font.SysFont('',70, italic = False, bold = False)
#---- MAIN BUTTONS
cosmetics_button = button((resolution_x/3)-180,(resolution_y/2)+40,250,80,"COSMETICS","White")
play_button = button((resolution_x/3)+200,(resolution_y/2)+40,250,80,"PLAY","White")
multiplayer_button = button((resolution_x/3)+325,(resolution_y/2)+80,250,40,"MULTIPLAYER","White") 
#---- PLAYERS COLOR
Player1Button = button((resolution_x/2)+100,(resolution_y/2)-340,250,40,"Player 1 Color","White")
Player2Button = button((resolution_x/2)+100,(resolution_y/2)-300,250,40,"Player 2 Color","White")
Player3Button = button((resolution_x/2)+100,(resolution_y/2)-260,250,40,"Player 3 Color","White")
Player4Button = button((resolution_x/2)+100,(resolution_y/2)-220,250,40,"Player 4 Color","White")
#---- CAPITAL
capital1 = button((resolution_x/2),(resolution_y/2)-200,250,40,"GIGAGOLF","Black")
capital2 = button((resolution_x/2),(resolution_y/2)+120,250,40,"CHOOSE YOUR GAMING MODE","Black")
capital3 = button((resolution_x/2),(resolution_y/2)-340,250,40,"SCORE TABLE","Black")
#---- BACK
back = button((resolution_x/2)+200,(resolution_y/2)+332,150,40,"BACK","White")
#---- PLAYERS GAME
player1 = button((resolution_x/2)-130,(resolution_y/2)+290,250,80,"1 PLAYER","White")
player2 = button((resolution_x/2)-130,(resolution_y/2)-260,250,80,"2 PLAYER","White")
player3 = button((resolution_x/2)-130,(resolution_y/2)-160,250,80,"3 PLAYER","White")
player4 = button((resolution_x/2)-130,(resolution_y/2)-60,250,80,"4 PLAYER","White")
#---- TABULKA na Y straně
lineY1 = button((resolution_x/2)-240,(resolution_y/2)-300,5,800,"","White")
#---- TABULKA na X straně
lineX1 = button((resolution_x/2)-400,(resolution_y/2)-240,800,5,"","White")
lineX2 = button((resolution_x/2)-400,(resolution_y/2)-80,800,5,"","White")
lineX3 = button((resolution_x/2)-400,(resolution_y/2)+80,800,5,"","White")
lineX4 = button((resolution_x/2)-400,(resolution_y/2)+240,800,5,"","White")
#---- TABULKA PLAYERS
player1table = button((resolution_x/2)-400,(resolution_y/2)-180,160,40,"PLAYER 1","black")
player2table = button((resolution_x/2)-400,(resolution_y/2)-20,160,40,"PLAYER 2","black")
player3table = button((resolution_x/2)-400,(resolution_y/2)+140,160,40,"PLAYER 3","black")
player4table = button((resolution_x/2)-400,(resolution_y/2)+300,160,40,"PLAYER 4","black")
#---- TABULKA INFO
timeinfo = button((resolution_x/2)-210,(resolution_y/2)-280,80,40,"SHOTS","black")
bumpinfo = button((resolution_x/2)-25,(resolution_y/2)-280,80,40,"OBJECTS DESTROYED","black")
wininfo = button((resolution_x/2)+230,(resolution_y/2)-280,80,40,"PLACEMENT","black")

#---- TABULKA INFO INSIDE 1
a1 = button((resolution_x/2)-210,(resolution_y/2)-180,80,40,str(ball1.shots),"black")
a2 = button((resolution_x/2)-210,(resolution_y/2)-20,80,40,str(ball2.shots),"black")
a3 = button((resolution_x/2)-210,(resolution_y/2)+140,80,40,str(ball3.shots),"black")
a4 = button((resolution_x/2)-210,(resolution_y/2)+300,80,40,str(ball4.shots),"black")
#---- TABULKA INFO INSIDE 2
b1 = button((resolution_x/2)-25,(resolution_y/2)-180,80,40,str(ball1.destroyed),"black")
b2 = button((resolution_x/2)-25,(resolution_y/2)-20,80,40,str(ball2.destroyed),"black")
b3 = button((resolution_x/2)-25,(resolution_y/2)+140,80,40,str(ball3.destroyed),"black")
b4 = button((resolution_x/2)-25,(resolution_y/2)+300,80,40,str(ball4.destroyed),"black")
#---- TABULKA INFO INSIDE 3
c1 = button((resolution_x/2)+230,(resolution_y/2)-180,80,40,str(ball1.placement),"black")
c2 = button((resolution_x/2)+230,(resolution_y/2)-20,80,40,str(ball2.placement),"black")
c3 = button((resolution_x/2)+230,(resolution_y/2)+140,80,40,str(ball3.placement),"black")
c4 = button((resolution_x/2)+230,(resolution_y/2)+300,80,40,str(ball4.placement),"black")
#---- TABULKA INFO INSIDE 3


fps=60
clock=pygame.time.Clock()
min_power = 1
max_power = 10
current_power = min_power
power_increment = 0.05
increasing_power = True
timer=0
shottimer=45
level_number=0

#----
pause = [False]
menu = [True]
menu2 = [False]

game = [False]
game1=[False]
game2 = [False]
game3 = [False]
game4 = [False]

tabulka1 = [False]
tabulka2 = [False]
tabulka3 = [False]
tabulka4 = [False]

costume = [False]
player1color = [False]
player2color = [False]
player3color = [False]
player4color = [False]

generator=True

none= [True]

while True:
    if menu[0]:
        screen.fill("white")
        blackbutton(cosmetics_button,font,menu,player1color,none)
        blackbutton(play_button,font,menu,menu2,none)
        whitebutton(capital1,font2)
    if menu2[0]:
        screen.fill("white")
        blackbutton(player1, font, menu2,game1,game)
        
        blackbutton(player2,font,menu2,game2,game)

        blackbutton(player3,font,menu2,game3,game)
        

        blackbutton(player4,font,menu2,game4,game)
        

        

        whitebutton(capital2,font3)
    

    if player1color[0]:
        screen.fill("white")
        blackbutton(back,font,player1color,menu,none)
        blackbutton(Player1Button,font,player1color,player2color,none)
        greybutton(Player2Button,font)
        greybutton(Player3Button,font)
        greybutton(Player4Button,font)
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
        
        
        color_r1=(cube1.y-100)/(600/255)
        color_g1=(cube2.y-100)/(600/255)
        color_b1=(cube3.y-100)/(600/255)
        ball1.color=(color_r1,color_g1,color_b1)


    if player2color[0]:
        screen.fill("white")
        blackbutton(back,font,player2color,menu,none)
        blackbutton(Player2Button,font,player2color,player3color,none)
        greybutton(Player1Button,font)
        greybutton(Player3Button,font)
        greybutton(Player4Button,font)
        pygame.draw.rect(screen,"red",pygame.Rect(97,100,10,605))
        pygame.draw.rect(screen,"green",pygame.Rect(197,100,10,605))
        pygame.draw.rect(screen,"blue",pygame.Rect(297,100,10,605))

        pygame.draw.rect(screen,cube4.color, pygame.Rect(cube4.x-cube4.width/1.5,cube4.y,cube4.height,cube4.width))
        pygame.draw.rect(screen,cube4.color, pygame.Rect(cube5.x-cube5.width/1.5,cube5.y,cube5.height,cube5.width))
        pygame.draw.rect(screen,cube4.color, pygame.Rect(cube6.x-cube6.width/1.5,cube6.y,cube6.height,cube6.width))
    
        pygame.draw.rect(screen,ball2.color, pygame.Rect(500,300,250,250))
    
        if pygame.mouse.get_pressed()[0] and cube4.x-cube4.width/1.5<pygame.mouse.get_pos()[0]<cube4.x+cube4.width:
            cube4.y= pygame.mouse.get_pos()[1]
        if cube4.y>700-cube4.height/2:
            cube4.y=700-cube4.height/2
        if cube4.y<100:
            cube4.y=100
            
        if pygame.mouse.get_pressed()[0] and cube5.x-cube5.width/1.5<pygame.mouse.get_pos()[0]<cube5.x+cube5.width:
            cube5.y= pygame.mouse.get_pos()[1]
        if cube5.y>700-cube5.height/2:
            cube5.y=700-cube4.height/2
        if cube5.y<100:
            cube5.y=100
        
        if pygame.mouse.get_pressed()[0] and cube6.x-cube6.width/1.5<pygame.mouse.get_pos()[0]<cube6.x+cube6.width:
            cube6.y= pygame.mouse.get_pos()[1]
        if cube6.y>700-cube6.height/2:
            cube6.y=700-cube6.height/2
        if cube6.y<100:
            cube6.y=100
        
        
        color_r2=(cube4.y-100)/(600/255)
        color_g2=(cube5.y-100)/(600/255)
        color_b2=(cube6.y-100)/(600/255)
        ball2.color=(color_r2,color_g2,color_b2)
        
    if player3color[0]:
        screen.fill("white")
        blackbutton(back,font,player3color,menu,none)
        blackbutton(Player3Button,font,player3color,player4color,none)
        greybutton(Player1Button,font)
        greybutton(Player2Button,font)
        greybutton(Player4Button,font)
        pygame.draw.rect(screen,"red",pygame.Rect(97,100,10,605))
        pygame.draw.rect(screen,"green",pygame.Rect(197,100,10,605))
        pygame.draw.rect(screen,"blue",pygame.Rect(297,100,10,605))

        pygame.draw.rect(screen,cube7.color, pygame.Rect(cube7.x-cube7.width/1.5,cube7.y,cube7.height,cube7.width))
        pygame.draw.rect(screen,cube7.color, pygame.Rect(cube8.x-cube8.width/1.5,cube8.y,cube8.height,cube8.width))
        pygame.draw.rect(screen,cube7.color, pygame.Rect(cube9.x-cube9.width/1.5,cube9.y,cube9.height,cube9.width))

    
        pygame.draw.rect(screen,ball3.color, pygame.Rect(500,300,250,250))

        if pygame.mouse.get_pressed()[0] and cube7.x-cube7.width/1.5<pygame.mouse.get_pos()[0]<cube7.x+cube7.width:
            cube7.y= pygame.mouse.get_pos()[1]
        if cube7.y>700-cube7.height/2:
            cube7.y=700-cube7.height/2
        if cube7.y<100:
            cube7.y=100
            
        if pygame.mouse.get_pressed()[0] and cube8.x-cube8.width/1.5<pygame.mouse.get_pos()[0]<cube8.x+cube8.width:
            cube8.y= pygame.mouse.get_pos()[1]
        if cube8.y>700-cube8.height/2:
            cube8.y=700-cube7.height/2
        if cube8.y<100:
            cube8.y=100
        
        if pygame.mouse.get_pressed()[0] and cube9.x-cube9.width/1.5<pygame.mouse.get_pos()[0]<cube9.x+cube9.width:
            cube9.y= pygame.mouse.get_pos()[1]
        if cube9.y>700-cube9.height/2:
            cube9.y=700-cube9.height/2
        if cube9.y<100:
            cube9.y=100

        
        color_r3=(cube7.y-100)/(600/255)
        color_g3=(cube8.y-100)/(600/255)
        color_b3=(cube9.y-100)/(600/255)
        ball3.color=(color_r3,color_g3,color_b3)

    if player4color[0]:
        screen.fill("white")
        blackbutton(back,font,player4color,menu,none)
        blackbutton(Player4Button,font,player4color,player1color,none)
        greybutton(Player1Button,font)
        greybutton(Player2Button,font)
        greybutton(Player3Button,font)
        pygame.draw.rect(screen,"red",pygame.Rect(97,100,10,605))
        pygame.draw.rect(screen,"green",pygame.Rect(197,100,10,605))
        pygame.draw.rect(screen,"blue",pygame.Rect(297,100,10,605))

        pygame.draw.rect(screen,cube10.color, pygame.Rect(cube10.x-cube10.width/1.5,cube10.y,cube10.height,cube10.width))
        pygame.draw.rect(screen,cube10.color, pygame.Rect(cube11.x-cube11.width/1.5,cube11.y,cube11.height,cube11.width))
        pygame.draw.rect(screen,cube10.color, pygame.Rect(cube12.x-cube12.width/1.5,cube12.y,cube12.height,cube12.width))
    
        pygame.draw.rect(screen,ball4.color, pygame.Rect(500,300,250,250))

        if pygame.mouse.get_pressed()[0] and cube10.x-cube10.width/1.5<pygame.mouse.get_pos()[0]<cube10.x+cube10.width:
            cube10.y= pygame.mouse.get_pos()[1]
        if cube10.y>700-cube10.height/2:
            cube10.y=700-cube10.height/2
        if cube10.y<100:
            cube10.y=100
            
        if pygame.mouse.get_pressed()[0] and cube11.x-cube11.width/1.5<pygame.mouse.get_pos()[0]<cube11.x+cube11.width:
            cube11.y= pygame.mouse.get_pos()[1]
        if cube11.y>700-cube11.height/2:
            cube11.y=700-cube10.height/2
        if cube11.y<100:
            cube11.y=100
        
        if pygame.mouse.get_pressed()[0] and cube12.x-cube12.width/1.5<pygame.mouse.get_pos()[0]<cube12.x+cube12.width:
            cube12.y= pygame.mouse.get_pos()[1]
        if cube12.y>700-cube12.height/2:
            cube12.y=700-cube12.height/2
        if cube12.y<100:
            cube12.y=100

        color_r4=(cube10.y-100)/(600/255)
        color_g4=(cube11.y-100)/(600/255)
        color_b4=(cube12.y-100)/(600/255)
        ball4.color=(color_r4,color_g4,color_b4)

    
        
        
    if tabulka1[0]:
        a1 = button((resolution_x/2)-210,(resolution_y/2)-180,80,40,str(ball1.shots),"black")
        a2 = button((resolution_x/2)-210,(resolution_y/2)-20,80,40,str(ball2.shots),"black")
        a3 = button((resolution_x/2)-210,(resolution_y/2)+140,80,40,str(ball3.shots),"black")
        a4 = button((resolution_x/2)-210,(resolution_y/2)+300,80,40,str(ball4.shots),"black")

        b1 = button((resolution_x/2)-25,(resolution_y/2)-180,80,40,str(ball1.destroyed),"black")
        b2 = button((resolution_x/2)-25,(resolution_y/2)-20,80,40,str(ball2.destroyed),"black")
        b3 = button((resolution_x/2)-25,(resolution_y/2)+140,80,40,str(ball3.destroyed),"black")
        b4 = button((resolution_x/2)-25,(resolution_y/2)+300,80,40,str(ball4.destroyed),"black")

        


        screen.fill("white")
        whitebutton(capital3,font2)
        greybutton(lineY1,font)
        greybutton(lineX1,font)
        greybutton(lineX2,font)
        greybutton(lineX3,font)
        greybutton(lineX4,font)
        whitebuttonlil(player1table,font)
        whitebuttonlil(timeinfo,font1)
        whitebuttonlil(bumpinfo,font1)
        whitebuttonlil(wininfo,font1)
        whitebuttonlil(a1,font)
        whitebuttonlil(b1,font)
        whitebuttonlil(c1,font)
    
    if tabulka2[0]:
        a1 = button((resolution_x/2)-210,(resolution_y/2)-180,80,40,str(ball1.shots),"black")
        a2 = button((resolution_x/2)-210,(resolution_y/2)-20,80,40,str(ball2.shots),"black")
        a3 = button((resolution_x/2)-210,(resolution_y/2)+140,80,40,str(ball3.shots),"black")
        a4 = button((resolution_x/2)-210,(resolution_y/2)+300,80,40,str(ball4.shots),"black")

        b1 = button((resolution_x/2)-25,(resolution_y/2)-180,80,40,str(ball1.destroyed),"black")
        b2 = button((resolution_x/2)-25,(resolution_y/2)-20,80,40,str(ball2.destroyed),"black")
        b3 = button((resolution_x/2)-25,(resolution_y/2)+140,80,40,str(ball3.destroyed),"black")
        b4 = button((resolution_x/2)-25,(resolution_y/2)+300,80,40,str(ball4.destroyed),"black")

        c1 = button((resolution_x/2)+230,(resolution_y/2)-180,80,40,str(ball1.placement),"black")
        c2 = button((resolution_x/2)+230,(resolution_y/2)-20,80,40,str(ball2.placement),"black")
        c3 = button((resolution_x/2)+230,(resolution_y/2)+140,80,40,str(ball3.placement),"black")
        c4 = button((resolution_x/2)+230,(resolution_y/2)+300,80,40,str(ball4.placement),"black")
        
        
        screen.fill("white")

        whitebutton(capital3,font2)
        greybutton(lineY1,font)
        greybutton(lineX1,font)
        greybutton(lineX2,font)
        greybutton(lineX3,font)
        greybutton(lineX4,font)
        whitebuttonlil(player1table,font)
        whitebuttonlil(player2table,font)
        whitebuttonlil(timeinfo,font1)
        whitebuttonlil(bumpinfo,font1)
        whitebuttonlil(wininfo,font1)
        whitebuttonlil(a1,font)
        whitebuttonlil(a2,font)
        whitebuttonlil(b1,font)
        whitebuttonlil(b2,font)
        whitebuttonlil(c1,font)
        whitebuttonlil(c2,font)

    
    if tabulka3[0]:
        a1 = button((resolution_x/2)-210,(resolution_y/2)-180,80,40,str(ball1.shots),"black")
        a2 = button((resolution_x/2)-210,(resolution_y/2)-20,80,40,str(ball2.shots),"black")
        a3 = button((resolution_x/2)-210,(resolution_y/2)+140,80,40,str(ball3.shots),"black")
        a4 = button((resolution_x/2)-210,(resolution_y/2)+300,80,40,str(ball4.shots),"black")

        b1 = button((resolution_x/2)-25,(resolution_y/2)-180,80,40,str(ball1.destroyed),"black")
        b2 = button((resolution_x/2)-25,(resolution_y/2)-20,80,40,str(ball2.destroyed),"black")
        b3 = button((resolution_x/2)-25,(resolution_y/2)+140,80,40,str(ball3.destroyed),"black")
        b4 = button((resolution_x/2)-25,(resolution_y/2)+300,80,40,str(ball4.destroyed),"black")

        c1 = button((resolution_x/2)+230,(resolution_y/2)-180,80,40,str(ball1.placement),"black")
        c2 = button((resolution_x/2)+230,(resolution_y/2)-20,80,40,str(ball2.placement),"black")
        c3 = button((resolution_x/2)+230,(resolution_y/2)+140,80,40,str(ball3.placement),"black")
        c4 = button((resolution_x/2)+230,(resolution_y/2)+300,80,40,str(ball4.placement),"black")

        screen.fill("white")
        whitebutton(capital3,font2)
        greybutton(lineY1,font)
        greybutton(lineX1,font)
        greybutton(lineX2,font)
        greybutton(lineX3,font)
        greybutton(lineX4,font)
        whitebuttonlil(player1table,font)
        whitebuttonlil(player2table,font)
        whitebuttonlil(player3table,font)
        whitebuttonlil(timeinfo,font1)
        whitebuttonlil(bumpinfo,font1)
        whitebuttonlil(wininfo,font1)
        whitebuttonlil(a1,font)
        whitebuttonlil(a2,font)
        whitebuttonlil(a3,font)
        whitebuttonlil(b1,font)
        whitebuttonlil(b2,font)
        whitebuttonlil(b3,font)
        whitebuttonlil(c1,font)
        whitebuttonlil(c2,font)
        whitebuttonlil(c3,font)

        
    if tabulka4[0]:
        a1 = button((resolution_x/2)-210,(resolution_y/2)-180,80,40,str(ball1.shots),"black")
        a2 = button((resolution_x/2)-210,(resolution_y/2)-20,80,40,str(ball2.shots),"black")
        a3 = button((resolution_x/2)-210,(resolution_y/2)+140,80,40,str(ball3.shots),"black")
        a4 = button((resolution_x/2)-210,(resolution_y/2)+300,80,40,str(ball4.shots),"black")

        b1 = button((resolution_x/2)-25,(resolution_y/2)-180,80,40,str(ball1.destroyed),"black")
        b2 = button((resolution_x/2)-25,(resolution_y/2)-20,80,40,str(ball2.destroyed),"black")
        b3 = button((resolution_x/2)-25,(resolution_y/2)+140,80,40,str(ball3.destroyed),"black")
        b4 = button((resolution_x/2)-25,(resolution_y/2)+300,80,40,str(ball4.destroyed),"black")

        c1 = button((resolution_x/2)+230,(resolution_y/2)-180,80,40,str(ball1.placement),"black")
        c2 = button((resolution_x/2)+230,(resolution_y/2)-20,80,40,str(ball2.placement),"black")
        c3 = button((resolution_x/2)+230,(resolution_y/2)+140,80,40,str(ball3.placement),"black")
        c4 = button((resolution_x/2)+230,(resolution_y/2)+300,80,40,str(ball4.placement),"black")
        screen.fill("white")
        whitebutton(capital3,font2)
        greybutton(lineY1,font)
        greybutton(lineX1,font)
        greybutton(lineX2,font)
        greybutton(lineX3,font)
        greybutton(lineX4,font)
        whitebuttonlil(player1table,font)
        whitebuttonlil(player2table,font)
        whitebuttonlil(player3table,font)
        whitebuttonlil(player4table,font)
        whitebuttonlil(timeinfo,font1)
        whitebuttonlil(bumpinfo,font1)
        whitebuttonlil(wininfo,font1)
        whitebuttonlil(a1,font)
        whitebuttonlil(a2,font)
        whitebuttonlil(a3,font)
        whitebuttonlil(a4,font)
        whitebuttonlil(b1,font)
        whitebuttonlil(b2,font)
        whitebuttonlil(b3,font)
        whitebuttonlil(b4,font)
        whitebuttonlil(c1,font)
        whitebuttonlil(c2,font)
        whitebuttonlil(c3,font)
        whitebuttonlil(c4,font)

        
    if game[0]:
        

        #výpočet síly míčku
        right_mouse_pressed = pygame.mouse.get_pressed()[2]
        if right_mouse_pressed:
                if increasing_power and not ball1.moving and not ball2.moving and not ball3.moving and not ball4.moving:
                    current_power += power_increment
                    if current_power >= max_power:
                        current_power = max_power
                        increasing_power = False
                        
                    
        elif current_power > min_power:
            current_power -= power_increment
            increasing_power = True
            if current_power <= min_power:
                increasing_power = True

        #jeden míček
        if game1[0]:
        #level 
            if timer>5:
                

                    screen.fill("chartreuse3")
                    
                    if level_number> len(level_list)-1:
                                tabulka1[0]=True
                                game1[0]=False
                    
                    else:
                        level_list[level_number].run(ball_list)


                    #míček
                    for i in range(1):
                        #střídání levelů
                        if ball_list[i].finish == 0:
                                border_collision(ball_list[i])
                                movement(ball_list[i])
                                if shottimer>=45:
                                    shot(ball_list[i])
                                    if ball_list[i].shot==1:
                                        shottimer=0
                                elif ball_list[i].shot==0 :
                                    shottimer+=1

                                if (ball_list[i].shot==1 and ball_list[i].moving==False) :
                                    ball_list[i].shot=0

                                ball_list[i].draw(screen)
                        else:
                            level_list[level_number].finished=True
                            if level_list[level_number].finished:
                                    
                                    level_number+=1
                                    for i in range(1):
                                        ball_list[i].finish=0
                                    ball1.turn=1
                                    ball_list[i].finish =0
                                    if level_number <= len(level_list)-1:
                                        ball1.x= level_list[level_number].ball1x
                                        ball1.y= level_list[level_number].ball1y

            else:
                timer+=1
                


        #dva míčky
        if game2[0]:
            if timer>5:
                #level 
                screen.fill("chartreuse3")
                if level1.finished !=True :
                    level1.run(ball_list)

                #míček
                
                if level_number> len(level_list)-1:
                            if ball1.shots>ball2.shots:
                                ball1.placement="2."
                                ball2.placement="1."
                            else:
                                ball1.placement="1."
                                ball2.placement="2."
                                
                                
                            tabulka2[0]=True
                            game2[0]=False
        
                else:
                    level_list[level_number].run(ball_list)
            
            
            
                for i in range(2): 
                    if ball_list[i].turn == 0 and ball_list[(i + 1) % 2].turn == 0:
                        ball_list[i].turn = 1

                    if ball_list[i].turn==1:
                        if ball_list[i].finish==0:
                            if shottimer>=45:
                                shot(ball_list[i])
                                if ball_list[i].shot==1:
                                    shottimer=0
                            elif ball_list[i].shot==0 :
                                shottimer+=1
                            if (ball_list[i].shot==1 and ball_list[i].moving==False) :
                                ball_list[i].shot=0
                                ball_list[i].turn=0
                                ball_list[(i+1)%2].turn=1
                        else:
                            ball_list[(i+1)%2].turn=1
                    
                    if ball_list[i].finish==0:
                        movement(ball_list[i])
                        ball_list[i].draw(screen)

                        border_collision(ball_list[i])
                        if ball_list[i].finish==0 and ball_list[(i+1)%2].finish==0:
                            ballcollision(ball_list[i],ball_list[(i+1)%2])
                        
                if (ball1.finish + ball2.finish)==2:
                    level_list[level_number].finished=True
                    if level_list[level_number].finished:
                            
                            level_number+=1
                            for i in range(2):
                                ball_list[(i+1)%2].finish=0
                            ball1.turn=1
                            if level_number <= len(level_list)-1:
                                ball1.x= level_list[level_number].ball1x
                                ball1.y= level_list[level_number].ball1y
                                ball2.x= level_list[level_number].ball2x
                                ball2.y= level_list[level_number].ball2y
            else:
                timer+=1


            
            





        #tři míčky
        if game3[0]:
            if timer>5:
                #level 
                screen.fill("chartreuse3")
                if level_number> len(level_list)-1:
                    if ball3.shots > ball2.shots > ball1.shots:
                        ball3.placement = "3."
                        ball2.placement = "2."
                        ball1.placement = "1."
                    elif ball3.shots > ball1.shots > ball2.shots:
                        ball3.placement = "3."
                        ball2.placement = "1."
                        ball1.placement = "2."
                    elif ball2.shots > ball3.shots > ball1.shots:
                        ball3.placement = "1."
                        ball2.placement = "3."
                        ball1.placement = "2."
                    elif ball2.shots > ball1.shots > ball3.shots:
                        ball3.placement = "1."
                        ball2.placement = "3."
                        ball1.placement = "2."
                        

                    elif ball1.shots > ball3.shots > ball2.shots:
                        ball1.placement = "3."
                        ball2.placement = "1."
                        ball3.placement = "2."
                        
                    elif ball1.shots > ball2.shots > ball3.shots:
                        ball1.placement = "3."
                        ball2.placement = "2."
                        ball3.placement = "1."
                
        
                    tabulka3[0]=True
                    game3[0]=False
        
                else:
                    level_list[level_number].run(ball_list)
                
                #míček
                for i in range(3):
                    if ball_list[i].turn == 0 and ball_list[(i + 1) % 3].turn == 0 and ball_list[(i + 2) % 3].turn == 0:
                        ball_list[i].turn = 1
                                
                    if ball_list[i].turn==1:
                        if ball_list[i].finish==0:
                            if shottimer>=45:
                                shot(ball_list[i])
                                if ball_list[i].shot==1:
                                    shottimer=0
                            elif ball_list[i].shot==0 :
                                shottimer+=1
                            if (ball_list[i].shot==1 and ball_list[i].moving==False) :
                                ball_list[i].shot=0
                                ball_list[i].turn=0
                                ball_list[(i+1)%3].turn=1
                        else:
                            ball_list[i].turn=0
                            ball_list[(i+1)%3].turn=1
                    
                    if ball_list[i].finish==0:
                        movement(ball_list[i])
                        ball_list[i].draw(screen)

                        border_collision(ball_list[i])
                        if ball_list[i].finish==0 and ball_list[(i+1)%3].finish==0:
                            ballcollision(ball_list[i],ball_list[(i+1)%3])
                    
                if (ball1.finish + ball2.finish + ball3.finish)==3:
                    level_list[level_number].finished=True
                    if level_list[level_number].finished:
                            level_number+=1
                            for i in range(3):
                                ball_list[(i+1)%3].finish=0
                            ball1.turn=1
                            if level_number <= len(level_list)-1:
                                ball1.x= level_list[level_number].ball1x
                                ball1.y= level_list[level_number].ball1y
                                ball2.x= level_list[level_number].ball2x
                                ball2.y= level_list[level_number].ball2y
                                ball3.x= level_list[level_number].ball3x
                                ball3.y= level_list[level_number].ball3y
            else:
                timer+=1
             
        #čtyři míčky
        if game4[0]:
            if timer>5: 
                
                #level 
                screen.fill("chartreuse3")
                if level_number> len(level_list)-1:
                    if ball4.shots > ball3.shots > ball2.shots > ball1.shots:
                        ball4.placement = "4."
                        ball3.placement = "3."
                        ball2.placement = "2."
                        ball1.placement = "1."  
                        tabulka4[0]=True
                        game4[0]=False


                    elif ball4.shots > ball3.shots > ball1.shots > ball2.shots:
                        ball4.placement = "4."
                        ball3.placement = "3."
                        ball2.placement = "1." 
                        ball1.placement = "2."
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball4.shots > ball2.shots > ball3.shots > ball1.shots:
                        ball4.placement = "4."
                        ball3.placement = "2."
                        ball2.placement = "3."
                        ball1.placement = "1." 
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball4.shots > ball2.shots > ball1.shots > ball3.shots:
                        ball4.placement = "4."
                        ball3.placement = "1." 
                        ball2.placement = "3."
                        ball1.placement = "1." 
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball4.shots > ball1.shots > ball2.shots > ball3.shots:
                        ball4.placement = "4."
                        ball3.placement = "1." 
                        ball2.placement = "2."
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball4.shots > ball1.shots > ball3.shots > ball2.shots:
                        ball4.placement = "4."
                        ball3.placement = "2."
                        ball2.placement = "1." 
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False                        

#---------------------------------------------------------------------------------
                    elif ball3.shots > ball4.shots > ball2.shots > ball1.shots :
                        ball4.placement = "3."
                        ball3.placement = "4."
                        ball2.placement = "2." 
                        ball1.placement = "1."
                        tabulka4[0]=True
                        game4[0]=False                         

                    elif ball3.shots > ball4.shots > ball1.shots > ball2.shots :
                        ball4.placement = "3."
                        ball3.placement = "4."
                        ball2.placement = "1." 
                        ball1.placement = "2."
                        tabulka4[0]=True
                        game4[0]=False                        
                    
                    elif ball3.shots > ball2.shots > ball4.shots > ball1.shots :
                        ball4.placement = "2."
                        ball3.placement = "4."
                        ball2.placement = "3."
                        ball1.placement = "1." 
                        tabulka4[0]=True
                        game4[0]=False                        
                    
                    elif ball3.shots > ball2.shots > ball1.shots > ball4.shots :
                        ball4.placement = "1." 
                        ball3.placement = "4."
                        ball2.placement = "3." 
                        ball1.placement = "2."
                        tabulka4[0]=True
                        game4[0]=False                        

                    elif ball3.shots > ball1.shots > ball4.shots > ball2.shots :
                        ball4.placement = "2."
                        ball3.placement = "4."
                        ball2.placement = "1."  
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False                         

                    elif ball3.shots > ball1.shots > ball2.shots > ball4.shots :
                        ball4.placement = "1." 
                        ball3.placement = "4."
                        ball2.placement = "2." 
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False                        
                    
#-------------------------------------------------------------------------------------
                    elif ball2.shots > ball4.shots > ball3.shots > ball1.shots:
                        ball4.placement = "3."
                        ball3.placement = "2." 
                        ball2.placement = "4." 
                        ball1.placement = "1." 
                        tabulka4[0]=True
                        game4[0]=False                        
                    elif ball2.shots > ball4.shots > ball1.shots > ball3.shots:
                        ball4.placement = "3."
                        ball3.placement = "1." 
                        ball2.placement = "4."
                        ball1.placement = "2." 
                        tabulka4[0]=True
                        game4[0]=False                        
                    elif ball2.shots > ball3.shots > ball4.shots > ball1.shots:
                        ball4.placement = "2." 
                        ball3.placement = "3."
                        ball2.placement = "4."
                        ball1.placement = "1." 
                        tabulka4[0]=True
                        game4[0]=False                        
                    elif ball2.shots > ball3.shots > ball1.shots > ball4.shots:
                        ball4.placement = "1." 
                        ball3.placement = "3."
                        ball2.placement = "4."
                        ball1.placement = "2." 
                        tabulka4[0]=True
                        game4[0]=False                        
                    elif ball2.shots > ball1.shots > ball3.shots > ball4.shots:
                        ball4.placement = "1." 
                        ball3.placement = "2." 
                        ball2.placement = "4."
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False                        
                    elif ball2.shots > ball1.shots > ball4.shots > ball3.shots:
                        ball4.placement = "2."  
                        ball3.placement = "1." 
                        ball2.placement = "4."
                        ball1.placement = "3."
                        tabulka4[0]=True
                        game4[0]=False                    









#------------------------------------------------------------------------------

                    elif ball1.shots > ball2.shots > ball3.shots > ball4.shots:
                        ball4.placement = "1." 
                        ball3.placement = "2." 
                        ball2.placement = "3." 
                        ball1.placement = "4."
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball1.shots > ball2.shots > ball4.shots > ball3.shots:
                        ball4.placement = "2." 
                        ball3.placement = "1."
                        ball2.placement = "3."
                        ball1.placement = "4."
                        tabulka4[0]=True
                        game4[0]=False

                    elif ball1.shots > ball3.shots > ball4.shots > ball2.shots:
                        ball4.placement = "2." 
                        ball3.placement = "3."
                        ball2.placement = "1."
                        ball1.placement = "4."

                        tabulka4[0]=True
                        game4[0]=False
                    elif ball1.shots > ball3.shots > ball2.shots > ball4.shots:
                        ball4.placement = "1." 
                        ball3.placement = "3."
                        ball2.placement = "2." 
                        ball1.placement = "4."
                        tabulka4[0]=True
                        game4[0]=False
                    elif ball1.shots > ball4.shots > ball3.shots > ball2.shots:
                        ball4.placement = "3."
                        ball3.placement = "2." 
                        ball2.placement = "1." 
                        ball1.placement = "4."
                        tabulka4[0]=True
                        game4[0]=False
                    elif ball1.shots > ball4.shots > ball2.shots > ball3.shots:
                        ball4.placement = "3."
                        ball3.placement = "1."
                        ball2.placement = "2." 
                        ball1.placement = "4."
                        tabulka4[0]=True
                        game4[0]=False


                                
                    
        
                else:
                    level_list[level_number].run(ball_list)
                #míčeky
                for i in range(4):
                    
                    if ball_list[i].turn==1:
                        if ball_list[i].finish==0:
                            if shottimer>=45:
                                shot(ball_list[i])
                                if ball_list[i].shot==1:
                                    shottimer=0
                            elif ball_list[i].shot==0 :
                                shottimer+=1
                            if (ball_list[i].shot==1 and ball_list[i].moving==False) :
                                ball_list[i].shot=0
                                ball_list[i].turn=0
                                ball_list[(i+1)%4].turn=1
                                
                        else:
                            ball_list[i].turn=0
                            ball_list[(i+1)%4].turn=1
                    
                    if ball_list[i].finish==0:
                        movement(ball_list[i])
                        ball_list[i].draw(screen)
                        border_collision(ball_list[i])
                        if ball_list[i].finish==0 and ball_list[(i+1)%4].finish==0:
                            ballcollision(ball_list[i],ball_list[(i+1)%4])
                                
                            if ball2.finish+ball4.finish==0:
                                ballcollision(ball_list[1],ball_list[3])
                            if ball1.finish+ball3.finish==0:
                                ballcollision(ball_list[2],ball_list[0])
                
                if (ball1.finish + ball2.finish + ball3.finish + ball4.finish)==4:
                    level_list[level_number].finished=True
                    if level_list[level_number].finished:
                            level_number+=1
                            for i in range(4):
                                ball_list[(i+1)%4].finish=0
                            ball1.turn=1
                            if level_number <= len(level_list)-1:
                                ball1.x= level_list[level_number].ball1x
                                ball1.y= level_list[level_number].ball1y
                                ball2.x= level_list[level_number].ball2x
                                ball2.y= level_list[level_number].ball2y
                                ball3.x= level_list[level_number].ball3x
                                ball3.y= level_list[level_number].ball3y
                                ball4.x= level_list[level_number].ball4x
                                ball4.y= level_list[level_number].ball4y
            else:
                timer+=1
    #nastavení fps       
    clock.tick(fps)
    #vypnutí okna
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    pygame.display.update()