
# ==========================================
# PROYECTO: PIEDRA, PAPEL O TIJERA
# Lenguaje: Python
# Descripcion: Juego entre el usuario y la computadora
# ==========================================

# Importamos random para generar elecciones aleatorias
import random

# Mostramos el titulo del juego en pantalla
print("================================")
print("     PIEDRA, PAPEL O TIJERA")
print("================================")

# Creamos una lista con las opciones disponibles
opciones = ["piedra", "papel", "tijera"]

# Inicializamos el marcador en cero
puntos_usuario = 0
puntos_computadora = 0

# Iniciamos un ciclo que permite jugar varias rondas
while True:

    # Mostramos el menu de opciones al jugador
    print("\nSelecciona una opcion:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir")

    # Solicitamos al usuario que ingrese su eleccion
    usuario = input("Ingresa tu opcion: ")

    # Comprobamos si el usuario desea salir del juego
    if usuario == "4":
        print("Gracias por jugar")
        break

    # Validamos que la opcion ingresada sea correcta
    if usuario not in ["1", "2", "3"]:
        print("Opcion incorrecta")
        continue

    # Convertimos el numero ingresado en una opcion de la lista
    eleccion_usuario = opciones[int(usuario) - 1]

    # La computadora selecciona una opcion aleatoria
    eleccion_computadora = random.choice(opciones)

    # Mostramos las elecciones de ambos participantes
    print("\nTu eleccion:", eleccion_usuario)
    print("Computadora:", eleccion_computadora)

    # Comprobamos si ambos participantes eligieron lo mismo
    if eleccion_usuario == eleccion_computadora:
        print("¡EMPATE!")

    # Evaluamos las condiciones en las que gana el usuario
    elif (
        (usuario == "1" and eleccion_computadora == "tijera") or
        (usuario == "2" and eleccion_computadora == "piedra") or
        (usuario == "3" and eleccion_computadora == "papel")
    ):
        print("¡GANASTE!")

        # Sumamos un punto al marcador del usuario
        puntos_usuario += 1

    # Si ninguna condicion anterior se cumple, gana la computadora
    else:
        print("¡PERDISTE!")

        # Sumamos un punto al marcador de la computadora
        puntos_computadora += 1

    # Mostramos el marcador actualizado de la partida
    print("\n--- MARCADOR ---")
    print("Jugador:", puntos_usuario)
    print("Computadora:", puntos_computadora)

# Mostramos el resultado cuando termina el juego
print("\nFIN DEL JUEGO")
print("Puntuacion final:")
print("Jugador:", puntos_usuario)
print("Computadora:", puntos_computadora)
