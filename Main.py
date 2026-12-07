import sys
import pygame
#from establece el archivo que esta importando
from Funciones_Juego import verificar_eventos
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

         verificar_eventos
        

        # permite que se realizen los cambios
         pygame.display.flip()

run_game()