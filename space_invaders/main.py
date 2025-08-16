import pygame
import random as rand
from Player import Player
from Alien import Alien
from Explosion import Explosion
from Gun import Bullet
from Bug_Bullets import Bug_Bullets
from Dig_Dug import Big_Bug
import enum
pygame.init()
width, height = 600, 800
screen = pygame.display.set_mode((600, 800))
bg_image = pygame.image.load('./assets/bg.png')
Boom_images = [pygame.image.load('./assets/exp1.png'),
pygame.image.load('./assets/exp2.png'),
pygame.image.load('./assets/exp3.png'),
pygame.image.load('./assets/exp4.png'),
pygame.image.load('./assets/exp5.png')]

Heart_image = pygame.image.load('./assets/heart.png')
Heart_image = pygame.transform.scale(Heart_image, (40, 40))

class GameState(enum.Enum):
    START_SCREEN = 1
    GAME = 2
    GAME_OVER =3

Game_state = GameState.START_SCREEN

Bug_images = [pygame.image.load('./assets/alien1.png'),
pygame.image.load('./assets/alien2.png'),
pygame.image.load('./assets/alien3.png'),
pygame.image.load('./assets/alien4.png'),
pygame.image.load('./assets/alien5.png')]

Enemy_direction = 2

Big_Bug = Big_Bug()
p1 = Player()



bullet_image = pygame.image.load('./assets/bullet.png')
Health = 600
health_bar = pygame.rect.Rect(0, 750, Health, 100)

Chamber = []
Hive = []
Nukes = []
Atomics = []
Hearts = []
for i in range(1):
    for j in range(1):
        Spawn = Alien(100 + i * 50, 100 + j * 50)
        Hive.append(Spawn)
for i in range(p1.lives):
    Heart = pygame.sprite.Sprite()
    Heart.image = Heart_image
    Heart.rect = Heart.image.get_rect()
    Heart.rect.x = 560 - i * 40
    Heart.rect.y = 0
    Hearts.append(Heart)
running = True
clock = pygame.time.Clock()
time = 0
Points = 0
font = pygame.font.Font('./assets/PressStart2P-Regular.ttf', 27)
Startscreen_message = font.render("Press Space to play", True, (255, 255, 255))
Death_message = font.render("You lose", True, (255, 255, 255))
Points_text = font.render("Points: " + str(Points), True, (255, 255, 255))
while running:

    dt = clock.tick(60)
    time += dt

    if Game_state == GameState.START_SCREEN:
        screen.blit(bg_image, (0, 0))
        screen.blit(Startscreen_message, (50, 400))


    elif Game_state == GameState.GAME:
        Points_text = font.render("Points: " + str(Points), True, (255, 255, 255))
        screen.blit(bg_image, (0, 0))
        screen.blit(Points_text, (0, 0))
        p1.draw(screen)
        Spawn.Buzz()
        for Boom in Nukes:
            Boom.Draw(screen)
        for BBs in Atomics:
            BBs.draw(screen)
        for B in Chamber:
            B.draw(screen)
        for Boom in Nukes:
            Boom.update(dt)
            if Boom.is_complete():
                Nukes.remove(Boom)
        for Spawn in Hive:
            Spawn.draw(screen)
            Spawn.Buzz()
        for Heart in Hearts:
            screen.blit(Heart.image, Heart.rect)
        if len(Hive) <= 0:
            Big_Bug.draw(screen)
            Big_Bug.descent()
            Big_Bug.Saitama()
            pygame.draw.rect(screen, (255, 0, 0), health_bar)
    elif Game_state == GameState.GAME_OVER:
        screen.blit(bg_image, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    if Game_state == GameState.GAME:

        for B in Chamber:
            B.fired()
        if Big_Bug.Has_descended:
            if Health >= 0:
                fire = rand.randint(1, 100)

                if fire <= 5:
                    BBs = Bug_Bullets(Big_Bug.sprite.rect.centerx, Big_Bug.sprite.rect.centery)
                    Atomics.append(BBs)

        if len(Hive) > 0:

            Shot = rand.randint(1, 100)

            if Shot <= 5:
                Dropers = rand.choice(Hive)
                BBs = Bug_Bullets(Dropers.sprite.rect.centerx, Dropers.sprite.rect.bottom)
                Atomics.append(BBs)

        for BBs in Atomics:
            BBs.drop()
            if BBs.sprite.rect.centery >= 800:
                Atomics.remove(BBs)

            if BBs.sprite.rect.colliderect(p1.sprite.rect):
                p1.take_damage(1)
                if not p1.is_alive():
                    Boom = Explosion(p1.sprite.rect.centerx - 50, p1.sprite.rect.top, 300)
                    Nukes.append(Boom)
                    if Heart in Hearts:
                        Hearts.remove(Heart)
                    Atomics.remove(BBs)
                    Game_state = GameState.GAME_OVER
                else:
                    Boom = Explosion(p1.sprite.rect.centerx - 50, p1.sprite.rect.top, 20)
                    Nukes.append(Boom)
                    if Heart in Hearts:
                        Hearts.remove(Heart)
                    Atomics.remove(BBs)
    if Game_state == GameState.START_SCREEN:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    Game_state = GameState.GAME
    elif Game_state == GameState.GAME:
        p1.input()
        #death
        for Spawn in Hive:

            for B in Chamber:
                if B.sprite.rect.colliderect(Spawn.sprite.rect):
                    Boom = Explosion(Spawn.sprite.rect.centerx, Spawn.sprite.rect.centery, 200)
                    Nukes.append(Boom)
                    Chamber.remove(B)
                    Hive.remove(Spawn)
                    Points += 1000
                    screen.blit(Points_text, (0, 0))
                    break
        for B in Chamber:
            if B.sprite.rect.top <= 0:
                Chamber.remove(B)
            if B.sprite.rect.colliderect(Big_Bug.sprite.rect):
                Health -= 6
                health_bar = pygame.rect.Rect(0, 750, Health, 100)
                if B in Chamber:
                    Chamber.remove(B)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    B = Bullet(p1.sprite.rect.centerx, p1.sprite.rect.centery)
                    Chamber.append(B)

    elif Game_state == GameState.GAME_OVER:
        screen.blit(bg_image, (0, 0))
        screen.blit(Death_message, (200, 400))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False



    pygame.display.flip()

pygame.quit()
exit(0)