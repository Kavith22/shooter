import pygame
import sys
pygame.init()
screen=pygame.display.set_mode(size=(1700,1000))
pygame.display.set_caption('Space Invader')
bg=pygame.image.load('PyGame/Space Invaders/Images/Backdrop.png')
red=pygame.image.load('PyGame/Space Invaders/Images/Red Spaceship.png')
yellow=pygame.image.load('PyGame/Space Invaders/Images/Yellow Spaceship.png')
backdrop=pygame.transform.scale(bg,(1700,1000))
redship=pygame.transform.scale(red,(75,75))
yellowship=pygame.transform.scale(yellow,(75,75))
yel=pygame.transform.rotate(yellowship,90.0)
red=pygame.transform.rotate(redship,270.0)
redx=1300
redy=500
yelx=400
yely=500
yelhealth=10
redhealth=10
font=pygame.font.SysFont('Comic sans',50)
bulletsr=[]

def draw():
    screen.blit(backdrop,(0,0))
    screen.blit(red,(redx,redy))
    screen.blit(yel,(yelx,yely))
    pygame.draw.rect(screen,'grey',(800,0,50,1000))
    text=font.render(str(yelhealth),True,'white')
    screen.blit(text,(10,10))
    text2=font.render(str(redhealth),True,'white')
    screen.blit(text2,(1610,10))
    for bullet in bulletsr:
        pygame.draw.rect(screen,'red',bullet)




def redmovement():
    global redx
    global redy
    pressedkeys=pygame.key.get_pressed()
    if pressedkeys[pygame.K_LEFT] and redx>=850:
        redx=redx-2
    if pressedkeys[pygame.K_RIGHT] and redx<=1620:
        redx=redx+2
    if pressedkeys[pygame.K_UP] and redy>=0:
        redy=redy-2
    if pressedkeys[pygame.K_DOWN] and redy<=920:
        redy=redy+2

def redbullet():
    pass

def yelmovement():
    global yelx
    global yely
    pressedkeys=pygame.key.get_pressed()
    if pressedkeys[pygame.K_a] and yelx>0:
        yelx=yelx-3
    if pressedkeys[pygame.K_d] and yelx<730:
        yelx=yelx+3
    if pressedkeys[pygame.K_w] and yely>=0:
        yely=yely-3
    if pressedkeys[pygame.K_s] and yely<=920:
        yely=yely+3

while True:
    draw()
    redmovement()
    yelmovement()
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_RCTRL:
                bulletr=pygame.Rect(redx+70,redy,10,5)
                bulletsr.append(bulletr)
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()