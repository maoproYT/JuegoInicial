import sys
import pygame

def run_game():
    pygame.init()
    #Establece las dimensiones de la pantalla 
    pantalla = pygame.display.set_mode((800, 600))
    #Nombre parte superior
    pygame.display.set_caption("Pablo aventuras")

    #color de fondo
    bg_color = (255,255,255 )
    while True:

         for event in pygame.event.get():
              if event.type == pygame.QUIT:
                   sys.exit()

         pantalla.fill(bg_color)


         pygame.display.flip()

run_game()