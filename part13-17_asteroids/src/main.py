# WRITE YOUR SOLUTION HERE:
import pygame
from random import randint
pygame.init()
window=pygame.display.set_mode((640,480))

class Robot:
    def __init__(self):
        self.robot=pygame.image.load("robot.png")
        self.rob_width=self.robot.get_width()
        self.rob_height=self.robot.get_height()
        self.x=0
        self.y=480-self.rob_height
        self.left=False
        self.right=False
    def blit(self,window):
        window.blit(self.robot,(self.x,self.y))


    def to_left(self):
        if self.x>=10:
            self.x-=10
    def to_right(self):
        if self.x+ self.rob_width<=630:
            self.x+=10
class Rock:
    def __init__(self):
        self.rocks=[]
        self.point=0
        
    def add(self):
        self.rock=pygame.image.load("rock.png")
        self.roc_width=self.rock.get_width()
        self.roc_height=self.rock.get_height()
        self.x=randint(0,640-self.roc_width)
        self.y=-randint(0, 100)
        self.rocks.append([self.x,self.y])
        self.out=False

    def blit(self,window):
        for item in self.rocks:
            window.blit(self.rock,(item[0],item[1]))
    def move(self):
        for item in self.rocks:            
            item[1]+=2
            if item[1]+self.roc_height>=480:
                exit()
             
    def print_points(self,window):        
        self.game_font=pygame.font.SysFont("Arial",24)
        self.text=self.game_font.render(f"Points: {self.point}", True, (255, 0, 0))
        window.blit(self.text, (500, 30)) 

                
    def hit_rock(self,robo: Robot()):
        count1 = 1

        for item in self.rocks:
            rock_left=item[0]
            rock_right=item[0]+self.roc_width
            rock_top=item[1]
            rock_bottom=item[1]+ self.roc_height

            robot_left=robo.x
            robot_right=robo.x+ robo.rob_width
            robot_top=robo.y
            robot_bottom=robo.y + robo.rob_height
            if robot_right>rock_left and robot_left<rock_right and robot_top<rock_bottom and robot_bottom>rock_top:
                self.rocks.remove(item)
                self.point+=1
                               
                print(f"rock number {count1} check ok") 
        count1 = count1+1
    def miss_rock(self):
        for item in self.rocks:
            x,y=item[0],item[1]
            if y+self.roc_height>=480:
                return True         
    
        


    


clock=pygame.time.Clock()
left=False
right=False
robot1=Robot()
count=0
rocks=Rock() 
while True:
    if count%100==0:               
        rocks.add()        
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                robot1.left=True
            if event.key==pygame.K_RIGHT:
                robot1.right=True
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT:
                robot1.left=False
            if event.key==pygame.K_RIGHT:
                robot1.right=False
    if robot1.left:
        robot1.to_left()
    if robot1.right:
        robot1.to_right()
    
    window.fill((0,0,0))
    robot1.blit(window)
    rocks.print_points(window)
    rocks.blit(window)
    rocks.move()
    if rocks.out:
        break
    rocks.hit_rock(robot1)  
    
       
    pygame.display.flip()
    clock.tick(60)
    count+=1


    