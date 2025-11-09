from constantes import*
import funciones_diseño as f
import funciones_logica_juego as func
import pygame as pygame
import sys


if __name__ == "__main__":

    pygame.init()
    pygame.mixer.init()
    

    historial = []
    apuestas = []
    
    jugando = True
    menu = True
    juego = False
    
     
    f.iniciar_musica("imagenes/soundtrack.mp3")

    while jugando:

        pantalla.blit(fondo, coordonedas_fondo)

        if menu:

            f.crear_menu_principal()

            posicion_raton = pygame.mouse.get_pos()
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    jugando = False

                elif evento.type == pygame.MOUSEBUTTONDOWN:  

                    if f.detectar_posicion_raton(posicion_raton, 300, 250, 200, 60):

                        juego = True
                        menu = False
                        f.iniciar_musica("imagenes/soundtrack2.mp3")

                    elif f.detectar_posicion_raton( posicion_raton, 300, 400, 200, 60):  
            
                        jugando = False  
                        pygame.quit()
                        sys.exit()
        
        
        
        elif juego:
            func.logica_juego(historial,apuestas)
        
        pygame.display.update()



        


        




