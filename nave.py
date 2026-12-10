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
        self.rect.centerx = self.pantalla_rect.centerx
        self.rect.bottom = self.pantalla_rect.bottom

        #funcionamiento del movimiento
        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right:
            self.rect.centerx +=1
        elif self.moving_left:
            self.rect.centerx -=1
        
    def blitme(self):
        #mostrar la nave en la ubicación
        self.pantalla.blit(self.imagen,self.rect)