import pygame
import pymunk
import pymunk.pygame_util
import random

pygame.init()

WIDTH=800
HEIGHT=600
FPS=60
PI=3.141592654
clock=pygame.time.Clock()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Balloon Pop')

pop_sound=pygame.mixer.Sound("pop-402323.mp3")

gameloop=True
gamewin_check=False
gamelose_check=False

draw_options=pymunk.pygame_util.DrawOptions(screen)
space=pymunk.Space()
space.gravity = (0,-50)

font=pygame.font.SysFont('Arial', 20)
font2=pygame.font.SysFont('Arial', 100)

gameover=font2.render("GAME OVER", True, "red")
gameover_rect=gameover.get_rect(center=(WIDTH/2,HEIGHT/2))

gamewin=font2.render("CONGRATULATIONS", True, "green")
gamewin_rect=gamewin.get_rect(center=(WIDTH/2,HEIGHT/2))

score=0
framecount=0

balloon_image=pygame.image.load('istockphoto-564578556-612x612-removebg-preview.png')
balloon_image=pygame.transform.scale(balloon_image,(60,90))

def create_balloons():
    balloon_body=pymunk.Body(1, pymunk.moment_for_box(1,(50,80)))
    x=random.randint(0,WIDTH-30)
    balloon_body.position=(x,HEIGHT-100)
    balloon_shape=pymunk.Poly.create_box(balloon_body,(50,80))
    balloon_shape.elasticity=0
    balloon_shape.friction=0
    space.add(balloon_body,balloon_shape)
    return(balloon_body,balloon_shape)

balloons=[]

balloon_limit=6000

while gameloop:
    screen.fill("black")
    space.step(1/60)
    framecount+=1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameloop=False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos=pygame.mouse.get_pos()
            mouse_rect=pygame.Rect(mouse_pos[0],mouse_pos[1],1,1)
            for body,shape in balloons:
                balloon_pos=body.position
                balloon_rect=pygame.Rect(balloon_pos.x,balloon_pos.y,50,80)
                if mouse_rect.colliderect(balloon_rect):
                    space.remove(body,shape)
                    balloons.remove((body,shape))
                    pop_sound.play()
                    score+=100
                    if score>=4000:
                        gamewin_check=True
    
    time=30-(framecount//60)
    if time==0 or framecount>1800:
        gamelose_check=True

    scoretext=font.render("Score:"+str(score), True, "white")
    text_surface=scoretext.get_rect()
    text_surface.topleft=(30,30)
    screen.blit(scoretext,text_surface)

    timetext=font.render("Timer:"+str(time)+" s", True, "white")
    text_surface2=scoretext.get_rect()
    text_surface2.topright=(WIDTH-30,30)
    screen.blit(timetext,text_surface2)

    if gamewin_check==True:
        screen.blit(gamewin,gamewin_rect)
        pygame.display.update()
        pygame.time.delay(1500) 
        gameloop=False

    if gamelose_check==True:
        screen.blit(gameover,gameover_rect)
        pygame.display.update()
        pygame.time.delay(1500)
        gameloop=False

    if random.randint(1,balloon_limit)<150:
        balloons.append(create_balloons())
    balloon_limit-=1

    for body,shape in balloons:
        balloon_pos=body.position
        screen.blit(balloon_image,(balloon_pos.x,balloon_pos.y))

    clock.tick(FPS)
    pygame.display.flip()
pygame.quit()