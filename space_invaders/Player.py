import pygame

width, height = 600, 800

class Player:

    def __init__(self):
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = pygame.image.load('./assets/spaceship.png')
        self.sprite.rect = self.sprite.image.get_rect()
        self.sprite.rect.x = 250
        self.sprite.rect.y = 660
        self.speed = 2
        self.lives = 5

    def take_damage(self, amount):

        self.lives -= amount

    def is_alive(self):
        return self.lives > 0

    def input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.sprite.rect.x += self.speed
            if self.sprite.rect.right >= width:
                self.sprite.rect.x = 525
            if self.sprite.rect.left <= 0:
                self.sprite.rect.x = 0

        if keys[pygame.K_LEFT]:
            self.sprite.rect.x -= self.speed
            if self.sprite.rect.right >= width:
                self.sprite.rect.x = 525
            if self.sprite.rect.left <= 0:
                self.sprite.rect.x = 0

    def draw(self, screen):
        screen.blit(self.sprite.image, self.sprite.rect)
