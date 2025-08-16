import pygame
BBullet_image = pygame.image.load('./assets/alien_bullet.png')

class Bug_Bullets:

    def __init__(self, x, y):
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = BBullet_image
        self.sprite.rect = BBullet_image.get_rect()
        self.sprite.rect.x = x
        self.sprite.rect.y = y
        self.speed = 5

    def draw(self,screen):
        screen.blit(self.sprite.image, self.sprite.rect)

    def drop(self):
        self.sprite.rect.y += self.speed