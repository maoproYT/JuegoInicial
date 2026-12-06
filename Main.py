import sys
import pygame
#from establece el archivo que esta importando
from nave import Nave
from configuraciones import Configuraciones
def run_game():
    pygame.init()
    las_configuraciones = Configuraciones()
    #set_mode establece las dimensiones
    pantalla = pygame.display.set_mode((
         las_configuraciones.screen_width,
         las_configuraciones.screen_height))
    
    #set_caption establece la barra de título
    pygame.display.set_caption("Pablo aventuras")

    # .fill establece el color de fondo de una apntalla
    pantalla.fill(las_configuraciones.bg_color)

    navecita = Nave(pantalla)
    navecita.blitme()

    

    #bucle inicial del juego
    while True:

         for event in pygame.event.get():
              if event.type == pygame.QUIT:
                   sys.exit()
        

        # permite que se realizen los cambios
         pygame.display.flip()

run_game()