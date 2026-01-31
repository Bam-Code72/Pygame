import pygame
#initialising the pygame window
pygame.init()
#creating screen
screen1=pygame.display.set_mode((600,600))
screen1.fill((34,21,169))
pygame.display.update()
#class for the rectangle
class Rect():
    def __init__(self,color,size):
        self.color=color
        self.size=size
        self.screen=screen1
    def draw(self):
        self.rectangle=pygame.draw.rect(self.screen,self.color,self.size)
#rectangle object
rect1=Rect("orange",(250,250,150,60))
square1=Rect("red",(60,40,160,160))
square2=Rect("red",(400,40,160,160))
rect2=Rect("red",(120,400,350,120))
while True:
    #quit event
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    rect1.draw()
    square1.draw()
    square2.draw()
    rect2.draw()
    pygame.display.update()
