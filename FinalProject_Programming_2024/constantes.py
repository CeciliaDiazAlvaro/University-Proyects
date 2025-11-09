import pygame as pygame

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)
AMARILLO_MARFIL = (255, 255, 204)
ANCHO = 800
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("CASINO BLACKJACK GAME")

fondo = pygame.image.load("imagenes/tapete.jpg") 
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO)) 
fondo_historial = pygame.image.load("imagenes/mapa.png")  
fondo_historial = pygame.transform.scale(fondo_historial, (ANCHO, ALTO))
fondo_perdedor = pygame.image.load("imagenes/perdiste.png") 
fondo_perdedor = pygame.transform.scale(fondo_perdedor, (ANCHO, ALTO))  
fondo_ganador = pygame.image.load("imagenes/ganaste.png") 
fondo_ganador = pygame.transform.scale(fondo_ganador, (ANCHO, ALTO))
fondo_empate = pygame.image.load("imagenes/empate.png") 
fondo_empate = pygame.transform.scale(fondo_empate, (ANCHO, ALTO))
coordonedas_fondo = (0, 0)

palos = ['♠', '♦', '♥', '♣']
cartas = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]



as_imagen = pygame.image.load("imagenes/as.png")
as_imagen = pygame.transform.scale(as_imagen, (100, 150))
joker_imagen = pygame.image.load("imagenes/joker.png")
joker_imagen = pygame.transform.scale(joker_imagen, (100, 150)) 

