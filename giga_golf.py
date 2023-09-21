import pygame,sys,time,math
resolution = 800, 800
screen = pygame.display.set_mode(resolution)
while True:
    screen.fill("chartreuse3")
    pygame.draw.circle(screen, "white", (400,400), 15)
    
    
    
    
    
    
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
