import random

    print("=== PIEDRA PAPEL O TIJERAS ===")


    print("1 = Piedra")


    print("2 = Papel")


    print("3 = Tijera")


jugador = int(input("Ingrese una opción: "))

computadora = random.randint(1,3)


    print("La computadora eligio:", computadora)

if jugador == computadora:
  

    print("EMPATE")

elif jugador == 1 and computadora == 3:
  

    print("GANASTE")

elif jugador == 2 and computadora == 1:
  
  
    print("GANASTE")


elif jugador == 3 and computadora == 2:
  
  
    print("GANASTE")

else:
  
    print("PERDISTE")

