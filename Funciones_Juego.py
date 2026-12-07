import sys
import pygame   

def verificar_eventos():
    #responder al uso del mouse
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

def actualizar_pantalla(las_configuraciones,pantalla,nave):
        # .fill establece el color de fondo de una apntalla
        pantalla.fill(las_configuraciones.bg_color)

        nave.blitme()


        # permite que se realizen los cambios
        pygame.display.flip()



    