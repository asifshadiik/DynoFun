import pygame
from sys import exit
def display_score():
    current_time = int(pygame.time.get_ticks()/1000)-start_time
    score_surf=text_font.render(f'{current_time}',False,(64,64,64))
    score_rect=score_surf.get_rect(center=(400,50))
    screen.blit(score_surf,score_rect)
    print(current_time)




pygame.init()
screen =pygame.display.set_mode((800,600))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock() 

text_font=pygame.font.Font('/Users/asifikbalshadik/codes/Pixeltype.ttf',60)
game_active=True
start_time=0
sky_surface=pygame.image.load('/Users/asifikbalshadik/codes/Game_Background_175.png').convert()
sky_surface=pygame.transform.scale(sky_surface,(800,600))

score_surf=text_font.render("Points:", False,(64,64,64))
score_rect=score_surf.get_rect(center=(400,50))

text_surface=text_font.render('DinoFun', False, 'brown')

cactus_surface=pygame.image.load('/Users/asifikbalshadik/codes/Cactus.png').convert_alpha()
cactus_surface=pygame.transform.scale(cactus_surface,(80,100))
cactus_rec=cactus_surface.get_rect(topright=(700,400))

player_surface=pygame.image.load('/Users/asifikbalshadik/codes/Idle/Armature_Idle_00.png').convert_alpha();
player_surface=pygame.transform.scale(player_surface,(90,120))
player_rec=player_surface.get_rect(topleft=(80,400))
player_gravity= 0;
#intro
player_stand=pygame.image.load('/Users/asifikbalshadik/codes/Gifs/Armature_Idle.gif').convert_alpha()
player_stand_rect=player_stand.get_rect(center=(400,300))

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
        if game_active:        
            if event.type==pygame.MOUSEBUTTONDOWN and player_rec.bottom >= 505:
                if player_rec.collidepoint(event.pos):
                    player_gravity=-22.   
            if event.type==pygame.KEYDOWN and player_rec.bottom>=505:
                if event.key==pygame.K_SPACE:
                    player_gravity=-22
        else:
            if event.type==pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active=True 
                start_time=int(pygame.time.get_ticks()/1000)
                cactus_rec.left=800       
        

    if game_active:
        screen.blit(sky_surface,(0,0))
        screen.blit(text_surface,(300,150)) 
        #pygame.draw.rect(screen,'#c0e8ec',score_rect) 
        #pygame.draw.rect(screen,'#c0e8ec',score_rect,10)
        #screen.blit(score_surf,score_rect)
        display_score()
        cactus_rec.x-=8
        if cactus_rec.right<=0:cactus_rec.left=800
        screen.blit(cactus_surface,cactus_rec) 

        player_gravity+=1;
        player_rec.y+=player_gravity
        if player_rec.bottom>=505:player_rec.bottom=505
        screen.blit(player_surface,player_rec)
    
        if player_rec.colliderect(cactus_rec):
            game_active=False
    else:
        screen.fill((255,199,44)) 
        screen.blit(player_stand,player_stand_rect)       
        
   
     




    pygame.display.update()
    clock.tick(90)
