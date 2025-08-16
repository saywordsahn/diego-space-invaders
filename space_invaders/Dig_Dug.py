import pygame
width, height = 600, 800
Big_Bug_Image = pygame.image.load('./assets/alien5.png')
Big_Bug_Image = pygame.transform.scale(Big_Bug_Image, (200, 170))

class Big_Bug:

    def __init__(self):
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = Big_Bug_Image
        self.sprite.rect = Big_Bug_Image.get_rect()
        self.sprite.rect.x = 200
        self.sprite.rect.y = -200
        self.sprite.speed = 1
        self.sprite.side_speed = 3
        self. direction = 1
        self.Has_descended = False

    def draw(self, screen):
        screen.blit(self.sprite.image, self.sprite.rect)

    def descent (self):
        self.sprite.rect.y += self.sprite.speed
        if self.sprite.rect.top >= 50:
            self.sprite.speed = 0
        if self.sprite.speed == 0:
            self.Has_descended = True

    def Saitama (self):
        self.sprite.rect.x += self.sprite.side_speed * self.direction
        if self.sprite.rect.right >= width:
            self.sprite.rect.right = width
            self.direction *= -1
        if self.sprite.rect.left <= 0:
            self.sprite.rect.left = 0
            self.direction *= -1