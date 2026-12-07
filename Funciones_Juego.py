import sys
import pygame   

def verificar_eventos():
    for event in pygame.event.get():
                  if event.type == pygame.QUIT:
                       sys.exit()
    #responder al uso del mouse
    ...