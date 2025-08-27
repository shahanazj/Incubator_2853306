import pygame
import random
from settings import *

class Bee:
    def __init__(self):
        random_size_value = random.uniform(BEE_SIZE_RANDOMIZE[0], BEE_SIZE_RANDOMIZE[1])
        size = (int(BEE_SIZES[0] * random_size_value),
                int(BEE_SIZES[1] * random_size_value))

        x = random.randint(0, SCREEN_WIDTH - size[0])
        y = random.randint(0, SCREEN_HEIGHT - size[1])
        self.rect = pygame.Rect(x, y, size[0], size[1])
        self.image = pygame.transform.scale(pygame.image.load("Assets/BEE.png"), size)

        self.dx = random.choice([-1,1]) * BEE_SPEED
        self.dy = random.choice([-1,1]) * BEE_SPEED

    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

        if self.rect.left <=0 or self.rect.right >= SCREEN_WIDTH:
            self.dx *= -1
        if self.rect.top <=0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.dy *= -1

    def draw(self, screen):
        screen.blit(self.image, self.rect)
