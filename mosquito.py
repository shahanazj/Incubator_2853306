import pygame
import random
from settings import *

class Mosquito:
    def __init__(self):
        random_size_value = random.uniform(MOSQUITO_SIZE_RANDOMIZE[0], MOSQUITO_SIZE_RANDOMIZE[1])
        size = (int(MOSQUITO_SIZES[0] * random_size_value),
                int(MOSQUITO_SIZES[1] * random_size_value))

        x = random.randint(0, SCREEN_WIDTH - size[0])
        y = random.randint(0, SCREEN_HEIGHT - size[1])
        self.rect = pygame.Rect(x, y, size[0], size[1])

        self.image = pygame.transform.scale(pygame.image.load("Assets/mosquito.png"), size)
        self.alive = True

        # random movement direction
        self.dx = random.choice([-1, 1]) * MOSQUITO_SPEED
        self.dy = random.choice([-1, 1]) * MOSQUITO_SPEED

    def move(self):
        if not self.alive:
            return
        self.rect.x += self.dx
        self.rect.y += self.dy

        # Bounce off screen edges
        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
            self.dx *= -1
        if self.rect.top <= 0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.dy *= -1

    def draw(self, screen):
        if self.alive:
            screen.blit(self.image, self.rect)
