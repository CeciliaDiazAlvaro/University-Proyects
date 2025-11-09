from constantes import *
import pygame as pygame
import funciones_logica_juego as f
import sys


def dibujar_carta(carta:str, x_posicion:int, y_posicion:int)->None:

    rectangulo_carta = (x_posicion, y_posicion, 110, 160)
    grosor = 3
    
    pygame.draw.rect(pantalla, BLANCO, rectangulo_carta)  
    pygame.draw.rect(pantalla, NEGRO, rectangulo_carta, grosor) 
    
    fuente_numero = pygame.font.Font("imagenes/font.ttf", 20) 
    fuente_palo = pygame.font.SysFont("Arial", 80)

    if carta[1] == '♦' or carta[1] == '♥':
        numero_carta = fuente_numero.render(carta[0], True, ROJO)
        simbolo_palo = fuente_palo.render(carta[1], False, ROJO)
    else:
        numero_carta = fuente_numero.render(carta[0], True, NEGRO)
        simbolo_palo = fuente_palo.render(carta[1], False, NEGRO)
    
    coordenadas_numero_superior = (x_posicion + 10, y_posicion + 10)
    centro_x = x_posicion + (112 - simbolo_palo.get_width()) // 2
    centro_y = y_posicion + (150 - simbolo_palo.get_height()) // 2
    coordenadas_simbolo = (centro_x, centro_y)

    numero_invertido = pygame.transform.rotate(numero_carta, 180)
    x_numero_inferior = x_posicion + 98 - numero_invertido.get_width() 
    y_numero_inferior = y_posicion + 150 - numero_invertido.get_height() 
    coordenadas_numero_inferior = (x_numero_inferior,y_numero_inferior)

    pantalla.blit(numero_carta, coordenadas_numero_superior) 
    pantalla.blit(numero_invertido, coordenadas_numero_inferior) 
    pantalla.blit(simbolo_palo, coordenadas_simbolo)
    

def posicionar_cartas(jugador:list, x_inicial:int, y_inicial:int)->None:

    espacio = 0
    for carta in jugador:
        x_posicion = x_inicial + espacio
        dibujar_carta(carta, x_posicion, y_inicial)
        espacio += 120

def dibujar_botones(texto:str, x_posicion:int, y_posicion:int, ancho:int, alto:int, color_boton:tuple, color_texto:tuple,menu:bool)->None:

    boton = (x_posicion, y_posicion, ancho, alto)
    grosor = 3 

    pygame.draw.rect(pantalla, color_boton, boton)
    pygame.draw.rect(pantalla, NEGRO, boton, grosor)

    if menu:
        fuente = pygame.font.Font("imagenes/font.ttf", 30)
    else:
        fuente = pygame.font.Font("imagenes/font.ttf", 20)
    texto_boton = fuente.render(texto, True, color_texto)

    x_boton = x_posicion + (ancho - texto_boton.get_width()) // 2
    y_boton = y_posicion + (alto - texto_boton.get_height()) // 2
    coordenadas_boton = (x_boton, y_boton)

    pantalla.blit(texto_boton, coordenadas_boton)


def detectar_posicion_raton(coord_raton:tuple, x_boton:int, y_boton:int, ancho_boton:int, alto_boton:int)->bool:

    x_raton, y_raton = coord_raton
    limite_x = x_boton + ancho_boton
    limite_y =  y_boton + alto_boton

    raton_en_boton = False
    if x_boton <= x_raton <= limite_x:
        if y_boton <= y_raton <= limite_y:
            raton_en_boton = True

    return raton_en_boton

def dibujar_boton_redondo(x_posicion:int, y_posicion:int, radio:int, color_interior:tuple, color_contorno:tuple, icono:str, color_icono:tuple)->None:

    coordenadas_boton = (x_posicion, y_posicion)
    contorno = radio + 4

    pygame.draw.circle(pantalla, color_contorno, coordenadas_boton, contorno)  
    pygame.draw.circle(pantalla, color_interior, coordenadas_boton, radio)  
    fuente = pygame.font.SysFont("Segoe UI Emoji", 30)
    simbolo = fuente.render(icono, False, color_icono)
    pantalla.blit(simbolo, (x_posicion - simbolo.get_width() // 2, y_posicion - simbolo.get_height() // 2))

def ubicar_raton(posicion_raton:tuple, x_posicion:int, y_posicion:int, radio:int)->bool:

    raton_en_boton = False

    x_raton = posicion_raton[0]
    y_raton = posicion_raton[1]
    diferencia_x = x_raton - x_posicion
    diferencia_y = y_raton - y_posicion
   

    distancia = ((diferencia_x) ** 2 + (diferencia_y) ** 2) ** 0.5
    
    if distancia <= radio:
        if pygame.mouse.get_pressed()[0]: 
            raton_en_boton = True

    return raton_en_boton 
        

def escribir_titulos(texto:str,fuente:object, color_texto:str, color_contorno:str, coordenadas_titulo:int)->None:

    titulo= fuente.render(texto, True, color_texto)
    contorno = fuente.render(texto, True, color_contorno)

    x_titulo, y_titulo = coordenadas_titulo

    desplazamiento = [(-3,-3),(3,-3),(-3,3),(3,3)]

    for x,y in desplazamiento:
        coordenadas_contorno = (x_titulo + x, y_titulo + y)
        pantalla.blit(contorno, coordenadas_contorno) 
    
    pantalla.blit(titulo, coordenadas_titulo)

def dibujar_contorno_imagenes(imagen:object, x_imagen:int, y_imagen:int)->None:

    grosor = 5
    ancho = imagen.get_width()
    alto = imagen.get_height()

    x_contorno = x_imagen - grosor
    y_contorno = y_imagen - grosor
    ancho_contorno = ancho + grosor*2
    alto_contorno = alto + grosor * 2

    figura = (x_contorno,y_contorno, ancho_contorno, alto_contorno)
    
    pygame.draw.rect(pantalla, NEGRO, figura)

def dibujar_imagenes(imagen:object,coordenadas_imagen:int)->None:

    x_imagen, y_imagen = coordenadas_imagen

    dibujar_contorno_imagenes(imagen, x_imagen, y_imagen)
    pantalla.blit(imagen, coordenadas_imagen)

def crear_historial(historial:list,pagina:int)->None:

    pantalla.blit(fondo_historial, coordonedas_fondo)

    fuente_titulo = pygame.font.Font("imagenes/font.ttf", 45)  
    x_titulo = 200
    y_titulo = 50
    coordenadas_titulo = (x_titulo, y_titulo)
    escribir_titulos("Historial", fuente_titulo, BLANCO, NEGRO, coordenadas_titulo)

    fuente_jugada = pygame.font.Font("imagenes/font.ttf", 17) 
    x_jugada = 25
    y_jugada = y_titulo + 90

    lineas_por_pagina = 8
    indice_inicial = pagina * lineas_por_pagina

    indice_final = indice_inicial + lineas_por_pagina
    if indice_final > len(historial):
        indice_final = len(historial)
    
    for i in range(indice_inicial, indice_final):
        jugada = historial[i]
        texto_jugada = fuente_jugada.render(jugada, True, NEGRO)
        pantalla.blit(texto_jugada, (x_jugada, y_jugada))
        y_jugada += 50

    dibujar_botones("Salir", 580, 527, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    if indice_final < len(historial):
        dibujar_boton_redondo(745, 70, 25, AMARILLO_MARFIL, NEGRO, "➡️", NEGRO)
    if pagina > 0:
        dibujar_boton_redondo(50, 70, 25, AMARILLO_MARFIL, NEGRO, "⬅️", NEGRO)


def crear_menu_principal()->None:

    pantalla.blit(fondo, coordonedas_fondo)
    fuente_titulo = pygame.font.Font("imagenes/font.ttf", 45)

    x_titulo = 45
    y_titulo = 57
    coordenadas_titulo = (x_titulo,y_titulo)

    escribir_titulos("CASINO BLACKJACK",fuente_titulo,BLANCO,NEGRO,coordenadas_titulo)

    dibujar_botones("Jugar", 300, 250, 200, 80, AMARILLO_MARFIL, NEGRO,True)
    dibujar_botones("Salir", 300, 400, 200, 80, AMARILLO_MARFIL, NEGRO,True)

    x_as = 200 - as_imagen.get_width()
    y_as = 180
    coordenadas_as = (x_as,y_as)

    dibujar_imagenes(as_imagen,coordenadas_as)

    x_joker = 620
    y_joker = 400
    coordenadas_joker = (x_joker,y_joker)

    dibujar_imagenes(joker_imagen,coordenadas_joker)

def crear_juego(jugador:list, crupier:list, puntuacion_jugador:int,apuesta_jugada:int)->None:

    posicionar_cartas(jugador, 50, 415)
    posicionar_cartas(crupier[:1], 50, 115)  

    fuente = pygame.font.Font("imagenes/font.ttf", 25)
    puntuacion = fuente.render(f"Tu puntuacion: {puntuacion_jugador}", True, BLANCO)
    coordenadas_puntuacion = (50, 350)
    apuesta = fuente.render(f"Apuesta: {apuesta_jugada}€", True, BLANCO)
    coordenadas_apuesta = (50,40)

    pantalla.blit(puntuacion, coordenadas_puntuacion)
    pantalla.blit(apuesta, coordenadas_apuesta)

    dibujar_botones("Carta", 580, 450, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_botones("Parar", 580, 525, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_botones("Apostar", 400, 30, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_boton_redondo(750, 70, 30, AMARILLO_MARFIL, NEGRO, "⏸️",NEGRO)
    dibujar_boton_redondo(750, 150, 30, AMARILLO_MARFIL, NEGRO, "🔄",NEGRO)



def iniciar_musica(musica:str)->None:

    pygame.mixer.music.load(musica)
    pygame.mixer.music.set_volume(0.5)  
    pygame.mixer.music.play(-1)

def salir(apuestas:list,apuesta:int)->None:

    pantalla.blit(fondo,coordonedas_fondo)
    fuente_titulo = pygame.font.Font("imagenes/font.ttf", 45)

    x_titulo = 45
    y_titulo = 57
    coordenadas_titulo = (x_titulo,y_titulo)

    escribir_titulos("CASINO BLACKJACK",fuente_titulo,BLANCO,NEGRO,coordenadas_titulo)

    fuente_subtitulo = pygame.font.Font("imagenes/font.ttf", 40)
    x_subtitulo = 60
    y_subtitulo = 500
    coordenadas_subtitulo = (x_subtitulo,y_subtitulo)

    escribir_titulos("GRACIAS POR JUGAR",fuente_subtitulo,BLANCO,NEGRO,coordenadas_subtitulo)

    total = f.actualizar_apuestas(apuestas,apuesta)
    fuente_apuesta = pygame.font.Font("imagenes/font.ttf", 30)
    x_resultado = 200
    y_resultado = 270
    coordenadas_resultado = (x_resultado,y_resultado)
    escribir_titulos(f"Resultado: {total}€",fuente_apuesta,BLANCO,NEGRO,coordenadas_resultado)

    pygame.display.update()
    pygame.time.wait(4000)

def pausar(musica:bool)->None:

    pantalla.blit(fondo, coordonedas_fondo)
    ancho = pantalla.get_width() - 300
    alto = pantalla.get_height()-100
    rectangulo = (150,50,ancho, alto)
    grosor = 7
    pygame.draw.rect(pantalla, NEGRO, rectangulo, grosor)

    fuente_titulo = pygame.font.Font("imagenes/font.ttf", 45)
    x_titulo = 300
    y_titulo = 90
    coordenadas_titulo = (x_titulo,y_titulo)

    escribir_titulos("PAUSA",fuente_titulo,BLANCO,NEGRO,coordenadas_titulo)
    dibujar_botones("Historial", 310, 200, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_botones("Reanudar", 310, 275, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_botones("Salir", 310, 350, 200, 60, AMARILLO_MARFIL, NEGRO, False)
    dibujar_boton_redondo(460, 475, 30, AMARILLO_MARFIL, NEGRO, "🏠",NEGRO)

    if musica:
        dibujar_boton_redondo(360, 475, 30, AMARILLO_MARFIL, NEGRO, "🔊",NEGRO)
    else:
        dibujar_boton_redondo(360, 475, 30, AMARILLO_MARFIL, NEGRO, "🔇",NEGRO)

def mostrar_resultados(fondo:object, texto:str)->None:
 
    fuente = pygame.font.Font("imagenes/font.ttf", 60)
           
    tamaño_texto = fuente.size(texto)
    ancho_texto = tamaño_texto[0]
    alto_texto = tamaño_texto[1]


    x_texto = (pantalla.get_width() - ancho_texto) // 2 
    y_texto = (pantalla.get_height() - alto_texto) // 2  
    coordenadas_texto = (x_texto, y_texto)

    tiempo_mostrado = pygame.time.get_ticks()  
    tiempo_espera = 2000  
    tiempo_parpadeo = 100  


    while pygame.time.get_ticks() - tiempo_mostrado < tiempo_espera:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        pantalla.blit(fondo, coordonedas_fondo)

        if (pygame.time.get_ticks() - tiempo_mostrado) // tiempo_parpadeo % 2 == 0:
            escribir_titulos(texto, fuente, ROJO, NEGRO, coordenadas_texto)  
        
        pygame.display.update()


    pygame.time.delay(200) 
    


