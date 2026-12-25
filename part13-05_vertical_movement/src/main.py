# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()
window = pygame.display.set_mode((640,480))
robot=pygame.image.load("robot.png")
distance=1
clock=pygame.time.Clock()
x=0
y=0

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))    
    window.blit(robot,(x,y))
    pygame.display.flip()
    y+=distance
    if y+robot.get_height()>=480:
        distance=-distance
    if y==0 and distance<0:
        distance=-distance
    clock.tick(60)