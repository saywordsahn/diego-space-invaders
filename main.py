import pygame
import pygame.display
import random as rand
pygame.init()
screen = pygame.display.set_mode((288, 512))
font = pygame.font.SysFont(None, 36)

text_surf = font.render("Hello Pygame!", True, (0, 0, 0))

bg_image = pygame.image.load('./assets/sprites/background-day.png')
points = 0

bird_image = pygame.image.load('./assets/sprites/redbird-downflap.png')
Bird = pygame.sprite.Sprite
Bird.image = bird_image
Bird.rect = bird_image.get_rect()
Bird.rect.x = 20
Bird.rect.y = 256

base_image = pygame.image.load('./assets/sprites/base.png')
base = pygame.sprite.Sprite()
base.image = base_image
base.rect = base_image.get_rect()
base.rect.x = 0
base.rect.y = 475

tpipe_image = pygame.transform.rotate(pygame.image.load('./assets/sprites/pipe-green.png'), 180)
tpipe = pygame.sprite.Sprite()
tpipe.image = tpipe_image
tpipe.rect = tpipe_image.get_rect()
tpipe.rect.x = 216
tpipe.rect.y = rand.randint(-280, -120)

bpipe_image = pygame.image.load('./assets/sprites/pipe-green.png')
bpipe = pygame.sprite.Sprite()
bpipe.image = bpipe_image
bpipe.rect = bpipe_image.get_rect()
bpipe.rect.x = 216
bpipe.rect.y = tpipe.rect.y + 125

GameOver_image = pygame.image.load('./assets/sprites/gameover.png')
Game_Over = pygame.sprite.Sprite()
Game_Over.image = GameOver_image
Game_Over.rect = GameOver_image.get_rect()
Game_Over.rect.x = 70
Game_Over.rect.y = 5

Is_Game_Over = False
font = pygame.font.SysFont(None, 36)

text_surf = font.render("Points", True, (0, 0, 0))
gravity = 0.2
Bird.velocity = 1
clock = pygame.time.Clock()
while True:
    Bird.rect.y += Bird.velocity
    Bird.velocity += gravity
    clock.tick(60)
    screen.blit(bg_image, (0, 0))
    screen.blit(bird_image, Bird.rect)
    screen.blit(bpipe.image, bpipe.rect)
    screen.blit(tpipe.image, tpipe.rect)
    screen.blit(base.image, base.rect)
    screen.blit(text_surf, (110, 0))

    bpipe.rect.x -= 1
    tpipe.rect.x -= 1
    if tpipe.rect.right <= 0:
        tpipe.rect.x = 288
        tpipe.rect.y = rand.randint(-280, -120)
        points += 1
        print(points)

    if bpipe.rect.right <= 0:
        bpipe.rect.x = 288
        bpipe.rect.y = tpipe.rect.bottom + 125

    if points >= 10:
        bpipe.rect.x -= 2
        tpipe.rect.x -= 2

    if points >= 30:
        bpipe.rect.x -= 3
        tpipe.rect.x -= 3

    if points >= 50:
        bpipe.rect.x -= 4
        tpipe.rect.x -= 4

    if Bird.rect.colliderect(tpipe.rect):
        screen.blit(Game_Over.image, Game_Over.rect)
        Is_Game_Over = True

    if Bird.rect.colliderect(bpipe.rect):
        screen.blit(Game_Over.image, Game_Over.rect)
        Is_Game_Over = True

    if Is_Game_Over == True:
        screen.blit(Game_Over.image, Game_Over.rect)


    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                Bird.velocity = -3