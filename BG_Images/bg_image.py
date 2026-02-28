import pygame,time
#initialising screen
pygame.init()
WIDTH=610
HEIGHT=410
Screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("4 Seasons")
#loading images
spring=pygame.image.load("spring_img.jpg")
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    Screen.blit(spring,(0,0))
    font=pygame.font.SysFont("ImperialScript-Regular",50)
    text1=font.render("Happy",True,"black")
    text2=font.render("Spring!",True,"black")
    Screen.blit(text1,(55,20))
    Screen.blit(text2,(180,20))
    pygame.display.update()
    time.sleep(1)
    #Second image
    summer=pygame.image.load("summer_img.jpg")
    Screen.blit(summer,(0,0))
    pygame.display.update()
    time.sleep(1)
pygame.quit()