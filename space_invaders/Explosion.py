import pygame

Boom_images = [pygame.image.load('./assets/exp1.png'),
    pygame.image.load('./assets/exp2.png'),
    pygame.image.load('./assets/exp3.png'),
    pygame.image.load('./assets/exp4.png'),
    pygame.image.load('./assets/exp5.png')]
width, height = 600, 800
screen = pygame.display.set_mode((600, 800))


class Explosion:

    def __init__(self, x, y, size):
        self.images = []
        for image in Boom_images:
            self.images.append(pygame.transform.scale(image, (size, size)))
        self.images = Boom_images
        self.size = 60
        self.sprite = pygame.sprite.Sprite()
        self.sprite.image = Boom_images[0]
        self.sprite.rect = self.sprite.image.get_rect()
        self.sprite.rect.x = x
        self.sprite.rect.y = y

        self.index = 0
        self.switch_time = 50
        self.total_time = 0

    def update(self, dt):
        self.total_time += dt

        if self.total_time > self.switch_time:
            self.index += 1
            # self.sprite.image = self.images[self.index]
            self.total_time = 0

    def is_complete(self):
        return self.index >= 5


    def Draw(self, screen):
        screen.blit(self.images[self.index], self.sprite.rect)
