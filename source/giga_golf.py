import pygame,sys,time,math
resolution = 800, 800
screen = pygame.display.set_mode(resolution)
class ball():
    def __init__(self, color,x,y, radius):
        self.radius = radius
        self.color = color
        self.x= x
        self.y= y
    def draw(self, surface):
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius)
        
ball = ball("white",400,400,10)
while True:
    angle = math.atan2(pygame.mouse.get_pos()[0]-ball.y, pygame.mouse.get_pos()[1]-ball.x)
    print(angle)
    
    
    
    screen.fill("chartreuse3")
    ball.draw(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
