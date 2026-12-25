# WRITE YOUR SOLUTION HERE:
import pygame
from random import randint
pygame.init()
window=pygame.display.set_mode((640,480))
robot=pygame.image.load("robot.png")
window.fill((0,0,0))
i=1
while i<=1000:
    x=randint(0,640)
    y=randint(0,480)
    window.blit(robot,(x,y))
    i+=1
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
