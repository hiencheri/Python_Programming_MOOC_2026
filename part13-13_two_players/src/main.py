# WRITE YOUR SOLUTION HERE:
import pygame
pygame.init()
window=pygame.display.set_mode((640,480))

robot=pygame.image.load("robot.png")
width=robot.get_width()
height=robot.get_height()

x1=100
y1=50
x2=200
y2=100

clock=pygame.time.Clock()
to_left1=False
to_left2=False
to_right1=False
to_right2=False
to_up1=False
to_up2=False
to_down1=False
to_down2=False

while True:
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                to_left1=True
            if event.key==pygame.K_RIGHT:
                to_right1=True
            if event.key==pygame.K_UP:
                to_up1=True
            if event.key==pygame.K_DOWN:
                to_down1=True
            if event.key==pygame.K_a:
                to_left2=True
            if event.key==pygame.K_d:
                to_right2=True
            if event.key==pygame.K_w:
                to_up2=True
            if event.key==pygame.K_s:
                to_down2=True
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT:
                to_left1=False
            if event.key==pygame.K_RIGHT:
                to_right1=False
            if event.key==pygame.K_UP:
                to_up1=False
            if event.key==pygame.K_DOWN:
                to_down1=False
            if event.key==pygame.K_a:
                to_left2=False
            if event.key==pygame.K_d:
                to_right2=False
            if event.key==pygame.K_w:
                to_up2=False
            if event.key==pygame.K_s:
                to_down2=False
        if event.type==pygame.QUIT:
            exit()
    if to_left1:
        x1-=2
    if to_right1:
        x1+=2
    if to_up1:
        y1-=2
    if to_down1:
        y1+=2

    if to_left2:
        x2-=2
    if to_right2:
        x2+=2
    if to_up2:
        y2-=2
    if to_down2:
        y2+=2
    x1=max(0,x1)
    x1=min(x1,640-width)
    x2=max(0,x2)
    x2=min(x2,640-width)
    y1=max(y1,0)
    y1=min(y1,480-height)
    y2=max(y2,0)
    y2=min(y2,480-height)
            
    window.fill((0,0,0))
    window.blit(robot,(x1,y1))
    window.blit(robot,(x2,y2))
    pygame.display.flip()

    clock.tick(60)

    