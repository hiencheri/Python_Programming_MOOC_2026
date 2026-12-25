# # WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()
window=pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
x=0
y=0
clock=pygame.time.Clock()
distance_x=1
distance_y=0

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    window.fill((0,0,0))
    window.blit(robot,(x,y))
    pygame.display.flip()
    x+=distance_x
    y+=distance_y
    if y==0 and x+robot.get_width()>=640:
        distance_x=0
        distance_y=1
    if x==640-robot.get_width() and y+robot.get_height()>=480:
        distance_x=-1
        distance_y=0
    if x==0 and y+robot.get_height()>=480:
        distance_x=0
        distance_y=-1
    if x==0 and y==0:
        distance_x=1
        distance_y=0
    clock.tick(60)
