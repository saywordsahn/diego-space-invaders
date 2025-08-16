import pygame
bullet_image = pygame.image.load('./assets/bullet.png')

class Bullet:

    def __init__(self, x, y):
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = bullet_image
        self.sprite.rect = bullet_image.get_rect()
        self.sprite.rect.x = x
        self.sprite.rect.y = y
        self.speed = 5

    def draw(self, screen):
        screen.blit(self.sprite.image, self.sprite.rect)

    def fired(self):
        self.sprite.rect.y -= self.speed

