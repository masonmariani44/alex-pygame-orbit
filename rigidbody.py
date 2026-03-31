import pygame
from pygame import Rect, Vector2
import math

class Rigidbody:
    
    def __init__(self, position, scale, velocity, mass, orbiting_object):
        
        self.position = position
        self.scale = scale
        self.velocity = velocity
        self.mass = mass
        self.orbiting_object = orbiting_object
        
        self.rect = Rect(0, 0, scale.x, scale.y)
        self.rect.center = position
        
    
    
    def Update(self):
        
        if self.orbiting_object is None:
            return
        
        dir_unnorm_x = self.orbiting_object.position.x - self.position.x
        dir_unnorm_y = self.orbiting_object.position.y - self.position.y 
        
        mag = math.sqrt(dir_unnorm_x**2 + dir_unnorm_y**2)
        
        dir_x = dir_unnorm_x / mag
        dir_y = dir_unnorm_y / mag
        
        self.velocity.x += dir_x * 2
        self.velocity.y += dir_y * 2
        
        self.rect.center += self.velocity
        self.position += self.velocity
        
        
        
    def Draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)