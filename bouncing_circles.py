import pgzrun,random
TITLE="Bouncy Circles"
WIDTH=600
HEIGHT=600
gravity=2000
class ball():
    def __init__(self,x,y,r):
        self.x=x
        self.y=y
        self.r=r
        self.vx=200
        self.vy=0
    def draw(self):
        color1=random.randint(0,255)
        color2=random.randint(0,255)
        color3=random.randint(0,255)
        fincol=(color1,color2,color3)
        pos=(self.x,self.y)
        screen.draw.filled_circle(pos,self.r,fincol)
#object creation
ball1=ball(60,60,40)
ball2=ball(185,210,60)
ball3=ball(280,90,50)
list1=[ball1,ball2,ball3]
def draw():  
    screen.fill("light blue")
    for a in list1:
        a.draw()
def update(ti):
    global list
    for a in list1:
        uy=a.vy
        a.vy+=gravity*ti
        a.y+=(uy+a.vy)*0.5*ti
        if a.y>600:
            a.y=600
            a.vy=-a.vy*0.9
    pass
pgzrun.go()