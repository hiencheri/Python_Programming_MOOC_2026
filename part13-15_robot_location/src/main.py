# WRITE YOUR SOLUTION HERE:
import pygame
from random import randint, choice
pygame.init()
window=pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
height=robot.get_height()
width=robot.get_width()
x=randint(0, 640-width)
y=randint(0,480-height)


clock=pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN:
            if event.pos[0] >=x or event.pos[0]<=x+width:
                x= choice(list(range(0,event.pos[0]))+ list(range(event.pos[0]+1,641-width)))
                y= choice(list(range(0,event.pos[1]))+ list(range(event.pos[1]+1,481-height)))
                
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))
    window.blit(robot,(x,y))
    pygame.display.flip()
            
    clock.tick(60)
            
