import pygame
import time

pygame.init()

WIDTH=600
HEIGHT=600

display_surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("BIRYJDAY CARD")

img=pygame.image.load("/Users/apple/Desktop/birthday thing/images/bg1.jpg")
image=pygame.transform.scale(img,(WIDTH,HEIGHT))


run=True
while run:
    font=pygame.font.SysFont("Times New Roman", 72)
    text=font.render("Happy",True,(0,0,0))
    text2=font.render("Birthday",True,(0,0,0))
    display_surface.fill((255,255,255))
    display_surface.blit(image,(0,0))
    display_surface.blit(text,(210,180))
    display_surface.blit(text2,(180,264))
    pygame.display.update()
    time.sleep(2)

    image2=pygame.image.load("/Users/apple/Desktop/birthday thing/images/bg2.jpg")
    font2=pygame.font.SysFont("Arial", 36)
    text3=font2.render("We wish you a bright future ahead",True,(0,0,0))
    display_surface.fill((255,255,255))
    display_surface.blit(image2,(0,0))
    display_surface.blit(text3,(30,30))
    pygame.display.update()
    time.sleep(2)

    image3=pygame.image.load("/Users/apple/Desktop/birthday thing/images/bg3.jpg")
    font3=pygame.font.SysFont("Arial", 36)
    text4=font3.render("Yum cake",True,(0,0,0))
    display_surface.fill((255,255,255))
    display_surface.blit(image3,(0,0))
    display_surface.blit(text4,(210,500))
    pygame.display.update()
    time.sleep(2)

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()

    