import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Sprites Simple")

colors = [(255,0,0), (0,255,0), (0,0,255), (255,255,0)]
WHITE = (255,255,255)

sprite1 = pygame.Rect(150, 150, 100, 100)
sprite2 = pygame.Rect(350, 150, 100, 100)
color1 = (255,0,0)
color2 = (0,0,255)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            color1 = random.choice(colors)
            color2 = random.choice(colors)

    screen.fill(WHITE)
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)
    pygame.display.flip()

pygame.quit()
