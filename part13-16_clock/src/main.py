# WRITE YOUR SOLUTION HERE:
import pygame
import datetime
import math
pygame.init()

window=pygame.display.set_mode((640,480))


now=datetime.datetime.now()
h=now.hour%12
m=now.minute
s=now.second


angle_h=3*math.pi/2 + (h+m/60+s/3600)*2*math.pi/12 
angle_m=3*math.pi/2 + (m+s/60)*2*math.pi/60
angle_s=3*math.pi/2 + s*2*math.pi/60
move_h=2*math.pi/12/3600
move_m=2*math.pi/3600
move_s=2*math.pi/60


clock=pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
    pos_hour_x=320+ math.cos(angle_h)*130
    pos_hour_y=240+ math.sin(angle_h)*130
    pos_minute_x=320+ math.cos(angle_m)*150
    pos_minute_y=240+ math.sin(angle_m)*150
    pos_second_x=320+ math.cos(angle_s)*180
    pos_second_y=240+ math.sin(angle_s)*180
    window.fill((0,0,0))
    pygame.draw.circle(window,(255,0,0), (320,240), 10)
    pygame.draw.circle(window,(255,0,0), (320,240), 200,2)

    pygame.draw.line(window,(255,0,0),(320,240),(pos_hour_x,pos_hour_y),2)
    pygame.draw.line(window,(0,255,0),(320,240),(pos_minute_x,pos_minute_y),2)
    pygame.draw.line(window,(0,0,255),(320,240),(pos_second_x,pos_second_y),2)
    
    
    pygame.display.flip()
    angle_h+=move_h
    angle_m+=move_m
    angle_s+=move_s

    clock.tick(1)

print(h)
print(m)
print(s)
    


    
