# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()
window=pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
width=robot.get_width()
height=robot.get_height()

to_left=False
to_right=False
to_up=False
to_down=False

x=320-width/2
y=240-height/2
clock=pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key== pygame.K_LEFT:
                to_left=True
            if event.key== pygame.K_RIGHT:
                to_right=True
            if event.key== pygame.K_UP:
                to_up=True
            if event.key== pygame.K_DOWN:
                to_down=True
        if event.type==pygame.KEYUP:
            if event.key== pygame.K_LEFT:
                to_left=False
            if event.key== pygame.K_RIGHT:
                to_right=False
            if event.key== pygame.K_UP:
                to_up=False
            if event.key== pygame.K_DOWN:
                to_down=False
        if event.type==pygame.QUIT:
            exit()
    if to_left:
        if x>=2:
            x-=2
    if to_right:
        if x+width<638:
            x+=2
    if to_up:
        if y>=2:
            y-=2
    if to_down:
        if y+height<478:
            y+=2
    window.fill((0,0,0))
    window.blit(robot,(x,y))
    pygame.display.flip()

    clock.tick(60)

    