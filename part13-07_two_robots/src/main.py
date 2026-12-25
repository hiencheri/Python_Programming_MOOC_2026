# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()

window=pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
width=robot.get_width()
height=robot.get_height()
x1=0
y1=20
x2=640-width
y2=100
distance1=1
distance2=-2
clock1=pygame.time.Clock()

def move(x: int,width: int, distance:int):
    if x+width>=640:
        distance=-distance
    elif distance<0 and x==0:
        distance=-distance
    return distance


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))
    window.blit(robot,(x1,y1))
    window.blit(robot,(x2,y2))
    pygame.display.flip()
    x1+=distance1
    distance1= move(x1,width,distance1)
    
    x2+=distance2
    distance2= move(x2,width,distance2)
    clock1.tick(60)
    


    