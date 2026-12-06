import sys
import pygame

def run_game():
    pygame.init()
    pantalla = pygame.display.set_mode((800, 600)) 
    pygame.display.set_caption("El comienzo de todo")


    while True:

         for event in pygame.event.get():
              if event.type == pygame.QUIT:
                   sys.exit