import pygame
import random

pygame.init()

Width, Height = 800, 600
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Color Changing Rectangles")

clock = pygame.time.Clock()

def random_color():
    return (random.choice([pygame.Color('blue'), pygame.Color('purple'), pygame.Color('yellow')]))

first_colour = pygame.Color('orange')
second_colour = pygame.Color('aqua')

first = pygame.Rect(100, 100, 50, 50)
second = pygame.Rect(300, 200, 60, 60)

first_speed = 5
second_speed = 5
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            

    keys = pygame.key.get_pressed()

    moved = False

    if keys[pygame.K_LEFT]:
        first.x -= second_speed
        moved = True
    if keys[pygame.K_RIGHT]:
        first.x += second_speed
        moved = True
    if keys[pygame.K_UP]:
        first.y -= second_speed
        moved = True
    if keys[pygame.K_DOWN]:
        first.y += second_speed
        moved = True

    
    if moved:
        first_colour = random_color()

    first.x = max(0, min(Width - first.width, first.x))
    first.y = max(0, min(Height - first.height, first.y))

    screen.fill((30, 30, 30))

    pygame.draw.rect(screen, first_colour, first)
    pygame.draw.rect(screen, second_colour, second)

    pygame.display.flip()
    clock.tick(60)
