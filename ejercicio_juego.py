# Trabajo autonomo 2
# Juego de piedra, papel o tijera (completo)

import random

# 1er paso: pedir datos al jugador
nombre = input("Nombre del jugador: ")

# Lista de opciones validas del juego
opciones = ["piedra", "papel", "tijera"]

# Marcador y rondas
puntos_jugador = 0
puntos_computadora = 0
ronda = 0

# Variable para saber si sigue jugando
seguir = "si"

while seguir == "si":
    ronda = ronda + 1
    print("Ronda", ronda)

    # 2do paso: repetir la pregunta hasta que la opcion sea valida
    jugador = ""
    while jugador not in opciones:
        jugador = input("Elige piedra, papel o tijera: ").strip().lower()

    computadora = random.choice(opciones)
    print(nombre, "eligio:", jugador)
    print("La computadora eligio:", computadora)

    # 3er paso: condicionales para saber quien gana
    if jugador == computadora:
        print("Empate")
    elif jugador == "piedra" and computadora == "tijera":
        print("Ganaste,", nombre)
        puntos_jugador = puntos_jugador + 1
    elif jugador == "papel" and computadora == "piedra":
        print("Ganaste,", nombre)
        puntos_jugador = puntos_jugador + 1
    elif jugador == "tijera" and computadora == "papel":
        print("Ganaste,", nombre)
        puntos_jugador = puntos_jugador + 1
    else:
        print("Perdiste, gana la computadora")
        puntos_computadora = puntos_computadora + 1

    print("Marcador:", puntos_jugador, "-", puntos_computadora)

    # Preguntar si quiere volver a jugar
    seguir = input("Quieres jugar otra vez? (si/no): ")

# Resultado final
print("Fin del juego")
print("Puntos de", nombre, ":", puntos_jugador)
print("Puntos de la computadora:", puntos_computadora)

if puntos_jugador > puntos_computadora:
    print("Ganaste el juego")
elif puntos_computadora > puntos_jugador:
    print("La computadora gana el juego")
else:
    print("Empate")