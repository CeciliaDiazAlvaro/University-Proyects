from constantes import *
import pygame as pygame
import random
import funciones_diseño as f 
import sys


def crear_baraja()->list:

    baraja = []
    for palo in palos:
        for carta in cartas:
            baraja.append((carta, palo))
    return baraja


def obtener_carta(baraja:list)->str:
    
    numero = random.randint(0, len(baraja) - 1)
    carta = baraja.pop(numero)
    return carta


def obtener_puntuacion(jugador: list) -> int:

    puntuacion = 0

    for carta in jugador:

        if carta[0] in ["J", "Q", "K"]:
            puntuacion += 10

        elif carta[0] == "A":

            if (puntuacion + 11) <= 21:
                puntuacion += 11
            else:
                puntuacion += 1

        else:
            puntuacion += int(carta[0])
    
    
    return puntuacion

def calcular_apuesta(apuesta_juego:int, resultado:str)->int:

    apuesta = 0
    if resultado == "GANASTE" or resultado == "¡BLACKJACK!":
        apuesta += apuesta_juego
        
    elif resultado == "FRACASO" or resultado == "PERDISTE":
        apuesta -= apuesta_juego

    return apuesta


def calcular_resultado(puntuacion_jugador:int,puntuacion_crupier:int,parar:bool)->str:

    resultado = ""

    if puntuacion_jugador == 21:
        resultado = "¡BLACKJACK!"

    elif puntuacion_jugador >21:
        resultado = "FRACASO"

    elif puntuacion_crupier >21:
        resultado = "GANASTE"
    
    elif puntuacion_jugador > puntuacion_crupier and parar:
        resultado = "GANASTE"
    
    elif puntuacion_jugador < puntuacion_crupier and parar:
        resultado = "PERDISTE"
    
    elif puntuacion_jugador == puntuacion_crupier and parar:
        resultado = "EMPATE"

    return resultado

def parar_juego(crupier:list,baraja:list,puntuacion_crupier:int)->int:

    while puntuacion_crupier < 18:
        carta = obtener_carta(baraja)
        crupier.append(carta)
        puntuacion_crupier = obtener_puntuacion(crupier) 
    
    return puntuacion_crupier


def obtener_fondo(resultado:str)->object:

    if resultado == "GANASTE" or resultado == "¡BLACKJACK!":
        fondo = fondo_ganador
    elif resultado == "FRACASO" or resultado == "PERDISTE":
        fondo = fondo_perdedor
    else:
        fondo = fondo_empate
    
    return fondo

def actualizar_apuestas(apuestas:list, apuesta:int)->int:

    apuestas.append(apuesta)
    total = 0
    for apuesta in apuestas:
        total += apuesta
    
    return total

def escribir_en_historial(puntuacion_jugador:int,puntuacion_crupier:int,parar:bool)->str:

    texto = ""

    if puntuacion_jugador == 21: 
        texto = "Jugador obtuvo un BlackJack"
    elif puntuacion_jugador >21:
        texto = "Jugador sobrepasó los 21 puntos"
    elif puntuacion_crupier >21:
        texto = "Crupier sobrepasó los 21 puntos"
    elif puntuacion_jugador > puntuacion_crupier and parar:
        texto = "Victoria del jugador"
    elif puntuacion_jugador < puntuacion_crupier and parar:
        texto = "Jugador perdió"
    elif puntuacion_jugador == puntuacion_crupier and parar:
        texto = "Empate del jugador y el crupier"
    
    return texto

def actulizar_historial(texto:str,apuesta:int,historial:list,apuestas:list)->None:

    if texto:

        total = actualizar_apuestas(apuestas,apuesta)
        historial.append(f"{texto}-> Total:{total}€")
    
    else:
        historial.append("Partida interrumpida")

def controlar_musica()->bool:

    if pygame.mixer.music.get_busy():
        musica = True
    else:
        musica = False
    
    return musica  


def logica_juego(historial:list,apuestas:list)->None:


    apuesta_juego = 0
    apuesta = 0
    baraja = crear_baraja()
    jugador = [obtener_carta(baraja), obtener_carta(baraja)]
    crupier = [obtener_carta(baraja), obtener_carta(baraja)]

    pausa = False
    parar = False
    apostado = False

    texto = ""

    while True:

        pantalla.blit(fondo, coordonedas_fondo)

        if  pausa:
            pausa = logica_pausa(pausa,apuesta,historial,apuestas)

        else:
            
            puntuacion_jugador = obtener_puntuacion(jugador)
            puntuacion_crupier = obtener_puntuacion(crupier)

            f.crear_juego(jugador, crupier, puntuacion_jugador, apuesta_juego)

            if apostado:

                if parar:
                    f.posicionar_cartas(crupier[1:], 170, 115)
                    pygame.display.update()
                    puntuacion_crupier = parar_juego(crupier,baraja,puntuacion_crupier)

                resultado = calcular_resultado(puntuacion_jugador,puntuacion_crupier,parar)
                apuesta = calcular_apuesta(apuesta_juego, resultado)
                texto = escribir_en_historial(puntuacion_jugador,puntuacion_crupier,parar)

                if resultado and texto:

                    f.posicionar_cartas(crupier[1:], 170, 115)
                    pygame.display.update()

                    if parar:
                        pygame.time.wait(2000)
                    else:
                        pygame.time.wait(1000)
                    
                    fondo_resultado = obtener_fondo(resultado)
                    f.mostrar_resultados(fondo_resultado,resultado)
                    actulizar_historial(texto,apuesta,historial,apuestas)
                    logica_juego(historial,apuestas)


        posicion_raton = pygame.mouse.get_pos()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif evento.type == pygame.MOUSEBUTTONDOWN:

                if f.detectar_posicion_raton(posicion_raton,  580, 450, 200, 60):  
                    carta = obtener_carta(baraja)
                    jugador.append(carta)
                
                elif f.detectar_posicion_raton(posicion_raton, 580, 525, 200, 60):   
                    parar = True  
                
                elif f.detectar_posicion_raton(posicion_raton, 400, 30, 200, 60):  
                    apuesta_juego += 100
                    apostado = True

                elif f.ubicar_raton(posicion_raton, 750, 70, 30):  
                    pausa = True 
                
                elif f.ubicar_raton(posicion_raton, 750, 150, 30): 
                    actulizar_historial(texto, apuesta, historial,apuestas)
                    logica_juego(historial,apuestas)
                


        pygame.display.update()

def logica_pausa(pausa:bool,apuesta:int,historial:list,apuestas:list)-> bool:

    pantalla_historial = False
    musica = controlar_musica()
    pagina = 0
    global menu
    global juego


    while pausa:

        if pantalla_historial:
            f.crear_historial(historial,pagina)
        
        else:
            f.pausar(musica)
        
        posicion_raton = pygame.mouse.get_pos()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif evento.type == pygame.MOUSEBUTTONDOWN:

                if f.detectar_posicion_raton(posicion_raton, 310, 200, 200, 60):  
                    pantalla_historial = True

                if pantalla_historial:
                        if f.detectar_posicion_raton(posicion_raton, 580, 527, 200, 60):
                            pantalla_historial = False

                        elif f.ubicar_raton(posicion_raton,  745, 70, 25):          
                            pagina += 1
                        elif f.ubicar_raton(posicion_raton, 50, 70, 25): 
                            pagina -= 1
                
                elif f.detectar_posicion_raton(posicion_raton,310, 275, 200, 60):
                    pausa = False
                    
                    
                elif  f.ubicar_raton(posicion_raton, 360, 475, 30):

                    if musica:
                        pygame.mixer.music.stop()
                        musica = False
                    
                    else:
                        f.iniciar_musica("imagenes/soundtrack2.mp3")
                        musica = True

                elif f.ubicar_raton(posicion_raton, 460, 475, 30):
                    menu = True
                    juego = False
                    pausa = False
            
                elif f.detectar_posicion_raton(posicion_raton, 310, 350, 200, 60):
                    f.salir(apuestas,apuesta)
                    pygame.quit()
                    sys.exit()

            pygame.display.update()



   


        
