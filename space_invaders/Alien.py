import pygame
import random as rand
width, height = 600, 800


Bug_images = [pygame.image.load('./assets/alien1.png'),
pygame.image.load('./assets/alien2.png'),
pygame.image.load('./assets/alien3.png'),
pygame.image.load('./assets/alien4.png'),
pygame.image.load('./assets/alien5.png')]

class Alien:

    def __init__(self, x, y):
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = rand.choice(Bug_images)
        self.sprite.rect = self.sprite.image.get_rect()
        self.sprite.rect.x = x
        self.sprite.rect.y = y
        self.speed = 2
        self.direction = 1

    def draw(self, screen):
        screen.blit(self.sprite.image, self.sprite.rect)

    def Buzz(self):
        self.sprite.rect.x += self.speed * self.direction
        if self.sprite.rect.right >= width:
            self.sprite.rect.right = width
            self.direction *= -1
        if self.sprite.rect.left <= 0:
            self.sprite.rect.left = 0
            self.direction *= -1