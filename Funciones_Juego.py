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
            if event.key == pygame.K_LEFT:
                 nave.moving_left = True
            if event.key == pygame.K_UP:
                 nave.moving_up = True
            if event.key == pygame.K_DOWN:
                 nave.moving_down = True
                 
        elif event.type == pygame.KEYUP:
             if event.key == pygame.K_RIGHT:
                  nave.moving_right = False
             if event.key == pygame.K_LEFT:   
                  nave.moving_left = False
             if event.key == pygame.K_UP:
                 nave.moving_up = False
             if event.key == pygame.K_DOWN:
                 nave.moving_down = False
             

def actualizar_pantalla(las_configuraciones,pantalla,nave):
        # .fill establece el color de fondo de una apntalla
        pantalla.blit(las_configuraciones.bg, (0,0))

        nave.blitme()


        # permite que se realizen los cambios
        pygame.display.flip()



    