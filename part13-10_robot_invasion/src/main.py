# WRITE YOUR SOLUTION HERE:
import pygame
from random import randint
pygame.init
window= pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
height=robot.get_height()
width=robot.get_width()

clock=pygame.time.Clock()
list_robot=[]
count=1
move_x=0
move_y=1
count_ite=0
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))
    if count<10 and count_ite%50==0:
        x= randint(0,640-width)
        y=-height
        f1=[x,y]
        list_robot.append(f1)
        count+=1
    else:
        pass
    for f in list_robot:
        window.blit(robot,f)       
        if f[1]+height <480:
            move_y=1
            move_x=0
        else:
            move_y=0
            if f[0] <=320:
                move_x=-1
            else:
                move_x=1
        f[1]+=move_y
        f[0]+=move_x 
    pygame.display.flip()
    count_ite+=1
                     
        
        
        

       
    clock.tick(60)
    
    