import sys
import pygame   

def verificar_eventos(nave):
    #responder al uso del teclado
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_RIGHT:
                 nave.moving_right = True
                 
        elif event.type == pygame.KEYUP:
             if event.key == pygame.K_RIGHT:
                  nave.moving_right = False
             

def actualizar_pantalla(las_configuraciones,pantalla,nave):
        # .fill establece el color de fondo de una apntalla
        pantalla.fill(las_configuraciones.bg_color)

        nave.blitme()


        # permite que se realizen los cambios
        pygame.display.flip()



    