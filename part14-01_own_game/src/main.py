# Complete your game here
import pygame
from random import randint

class Game:
    def __init__(self):
        pygame.init()    
        self.window=pygame.display.set_mode((640,480))
        pygame.display.set_caption("A coin rain")        
        self.monster=pygame.image.load("monster.png")
        self.coin=pygame.image.load("coin.png")

        self.robot=pygame.image.load("robot.png")
        self.left=False
        self.right=False
        self.up=False
        self.down=False
        self.robot_width=self.robot.get_width()
        self.robot_height=self.robot.get_height()
        self.robot_x=randint(0,640-self.robot_width)
        self.robot_y=480-self.robot_height
        
        self.coins_position=[]
        self.monsters_position=[]
        self.loca_monsters()
        self.loca_coins()
        self.point=0
        self.lives=3
        self.font=pygame.font.SysFont("Arial",24)
        self.clock=pygame.time.Clock()
        self.main_loop()
              
    def robot_move(self):
        if self.left:
            if self.robot_x>=4:
                self.robot_x-=4
        if self.right:
            if self.robot_x<=636-self.robot_width:
                self.robot_x+=4
        if self.down:
            if self.robot_y<=476-self.robot_height:
                self.robot_y+=4
        if self.up:
            if self.robot_y>=4:
                self.robot_y-=4
        
    def loca_monsters(self):                
        monster_width=self.monster.get_width()
        monster_height=self.monster.get_height()    
        while len(self.monsters_position)<3:
            x=randint(0,640-monster_width)
            y=-randint(0,1000)
            if [x,y] not in self.monsters_position and [x,y] not in self.coins_position:
                self.monsters_position.append([x,y])
                     
    def loca_coins (self):    
        coin_width=self.coin.get_width()
        coin_height=self.coin.get_height()
        while len(self.coins_position)<5:
            x=randint(0,640-coin_width)
            y=-randint(0,500)
            if [x,y] not in self.monsters_position and [x,y] not in self.coins_position:
                self.coins_position.append([x,y])
        
    def coins_move(self):
        for i in range(0, 5):            
            if self.coins_position[i][1]<438:            
                self.coins_position[i][1]+=1
                left_coin=self.coins_position[i][0]
                right_coin=self.coins_position[i][0]+self.coin.get_width()
                top_coin=self.coins_position[i][1]
                down_coin=self.coins_position[i][1]+self.coin.get_height()
                if self.robot_x< right_coin and self.robot_x+self.robot.get_width()>left_coin and self.robot_y<down_coin and self.robot_y+self.robot.get_height()>top_coin:
                    self.point+=1
                    self.coins_position[i][0]=randint(0,640-self.coin.get_width())
                    self.coins_position[i][1]=-randint(0,self.coin.get_height())
            else:
                self.coins_position[i][0]=randint(0,640-self.coin.get_width())
                self.coins_position[i][1]=-randint(0,self.coin.get_height())      
            
    def monsters_move(self):
        for i in range(3):           
            if self.monsters_position[i][1] <438:            
                self.monsters_position[i][1]+=1
                left_monster=self.monsters_position[i][0]
                right_monster=self.monsters_position[i][0]+self.monster.get_width()
                top_monster=self.monsters_position[i][1]
                down_monster=self.monsters_position[i][1]+self.monster.get_height()
                if self.robot_x< right_monster and self.robot_x+self.robot.get_width()>left_monster and self.robot_y<down_monster and self.robot_y+self.robot.get_height()>top_monster:
                    self.lives-=1
                    exit()            
            else:
                self.monsters_position[i][0]=randint(0,640-self.monster.get_width())
                self.monsters_position[i][1]=-randint(0,self.monster.get_height())    
   
    def main_loop(self):        
        while True:
            self.check_events()
            self.draw_window()
            self.robot_move()
            self.coins_move()
            self.monsters_move()
            self.clock.tick(60)

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.left=True
                if event.key == pygame.K_RIGHT:
                    self.right=True
                if event.key == pygame.K_UP:
                    self.up=True
                if event.key == pygame.K_DOWN:
                    self.down=True
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.left =False
                if event.key == pygame.K_RIGHT:
                    self.right =False
                if event.key == pygame.K_UP:
                    self.up =False
                if event.key == pygame.K_DOWN:
                    self.down =False

    def draw_window(self):
        self.window.fill((0,0,0))        
        self.window.blit(self.robot,(self.robot_x,self.robot_y))
        for cor in self.coins_position:
            self.window.blit(self.coin, (cor[0],cor[1]))
        for item in self.monsters_position:
            self.window.blit(self.monster,(item[0], item[1]))
        self.print_point()
        pygame.display.flip()
  
    def print_point(self):        
        text_point=self.font.render("Point: "+ str(self.point),True, (255,0,0))        
        self.window.blit(text_point, (500,10))
        

         
Game()