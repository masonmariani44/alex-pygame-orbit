import pygame
import sys
from rigidbody import Rigidbody
from pygame import Vector2

pygame.init()

width = 740
height = 480
screen = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()
FPS = 60

sun_rb = Rigidbody(Vector2(width/2, height/2), Vector2(10, 10), 
                   Vector2(0, 0), 1, None)

earth_rb = Rigidbody(Vector2(width/2 + 50, height/2), Vector2(4, 4), 
                   Vector2(0, 1), 1, sun_rb)

while True:
    
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    earth_rb.Update()
    sun_rb.Update()
    earth_rb.Draw(screen)
    sun_rb.Draw(screen)
            
    clock.tick(FPS)
    pygame.display.flip()
            
    