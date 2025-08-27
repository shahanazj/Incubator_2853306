import pygame
from settings import *

class Hand:
    def __init__(self):
        self.orig_image = pygame.transform.scale(
            pygame.image.load("Assets/hand.png"), HAND_SIZES)
        self.image = self.orig_image.copy()
        self.rect = self.image.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        self.is_closed = False

    def update(self, x, y, closed):
        self.rect.center = (x, y)
        self.is_closed = closed

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def draw_hitbox(self, screen):
        pygame.draw.rect(screen, (255,0,0), self.rect, 2)
