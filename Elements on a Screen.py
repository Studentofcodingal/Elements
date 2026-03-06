import pygame
pygame.init()

pygame.display.set_caption('Elements on a Screen')
screen = pygame.display.set_mode((640, 480))

done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((255,255,255))  # white background

    pygame.draw.rect(screen, (0,125,255), pygame.Rect(195, 190, 250, 100))

    pygame.display.flip()