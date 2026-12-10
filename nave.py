import sys
import pygame


#funcionamiento de la nave
class Nave():
    def __init__(self,pantalla):
        self.pantalla = pantalla
        self.height = 80
        self.width = 60
    #cargar imagen rect(rectangle) 
        self.imagen = pygame.image.load("Imagenes/Nave_Alien.png")
        self.imagen = pygame.transform.scale(self.imagen,
                                              (self.width, self.height))
        self.rect = self.imagen.get_rect()
        self.pantalla_rect = pantalla.get_rect()

        #posicion inicial
        self.rect.centery = self.pantalla_rect.centerx
        self.rect.centerx = self.pantalla_rect.centerx
        self.rect.bottom = self.pantalla_rect.bottom

        #funcionamiento del movimiento
        self.moving_right = False
        self.moving_left = False
        self.moving_down = False
        self.moving_up = False

    def update(self):
        if self.moving_right:
            self.rect.centerx +=1
        elif self.moving_left:
            self.rect.centerx -=1
        elif self.moving_down:
            self.rect.centery +=1
        elif self.moving_up:
            self.rect.centery -=1
        
    def blitme(self):
        #mostrar la nave en la ubicación
        self.pantalla.blit(self.imagen,self.rect)