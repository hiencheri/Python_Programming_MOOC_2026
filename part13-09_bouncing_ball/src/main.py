# WRITE YOUR SOLUTION HERE:
import pygame
import math
from random import randint,choice
pygame.init()
window=pygame.display.set_mode((640,480))
ball=pygame.image.load("ball.png")
width=ball.get_width()
x=randint(0,640-width)
y=randint(0,480-width)
move_x=randint(1,2)
move_y=randint(1,2)

clock=pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))
    window.blit(ball,(x,y))
    pygame.display.flip()
    x+=move_x   
    y+=move_y
    if (x<=0 and move_x<0) or (x+width>=640 and move_x>0):
        move_x=-move_x
    
    
    if (y<=0 and move_y<0) or (y+ width>=480 and move_y>0):
        move_y=-move_y

    

    clock.tick(60)