import pygame
import random as rand

pygame.init()
width = 288
height = 512
screen = pygame.display.set_mode((288, 512))
bg_image = pygame.image.load('./assets/sprites/background-day.png')
images = [pygame.image.load('./assets/sprites/redbird-downflap.png'),
          pygame.image.load('./assets/sprites/redbird-upflap.png'),
          pygame.image.load('./assets/sprites/redbird-midflap.png')]

Flock = []
points = 0

clock = pygame.time.Clock()
for i in range(30):
    Bird = pygame.sprite.Sprite()
    Bird.image = pygame.transform.scale(rand.choice(images), (rand.randint(20, 50), rand.randint(20, 50)))
    Bird.rect = Bird.image.get_rect()
    Bird.rect.x = rand.randint(0, width)
    Bird.rect.y = rand.randint(0, height)
    Bird.velocity = 0
    Flock.append(Bird)

while True:
    clock.tick(60)
    screen.blit(bg_image, (0, 0))
    for bird in Flock:
        bird.rect.y += 1
        if points >= 20:
            bird.rect.y += 2
        if points >= 40:
            bird.rect.y += 4
        if points >= 100:
            bird.rect.y += 10
        if points >= 200:
            bird.rect.y += 20
    for Bird in Flock:
        screen.blit(Bird.image, Bird.rect)
        if Bird.rect.top >= 512:
            Bird.rect.y = 8
    for bird in Flock:
        bird.rect.y += bird.velocity
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)

        if event.type == pygame.MOUSEBUTTONDOWN:

            for bird in Flock:

                if bird.rect.collidepoint(event.pos):
                    bird.velocity = - 5
                    if Bird.rect.bottom == 512:
                        Bird.velocity = Bird.velocity * -1
                    if Bird.rect.top == 0:
                        Bird.velocity = Bird.velocity * -1
                    if Bird.rect.right == 288:
                        Bird.Xvelocity = Bird.Xvelocity * -1
                    if Bird.rect.left == 0:
                        Bird.Xvelocity = Bird.Xvelocity * -1
                    bird.rect.y = 0
                    bird.rect.x = rand.randint(0, 288)
                    points += 1
                    print(points)

    pygame.display.flip()
