

nombre1 = input("¿Cómo se llamará el jugador 1? ")
nombre2 = input("¿Cómo se llamará el jugador 2? ")

cant_intentos = 0
cant_max = 5

while cant_intentos < cant_max:

    while True:  # se repite hasta que haya ganador

        jugador1 = input(f"{nombre1}, ¿qué eliges? piedra, papel o tijera: ").lower()
        jugador2 = input(f"{nombre2}, ¿qué eliges? piedra, papel o tijera: ").lower()

        if jugador1 == jugador2:
            print("Empate, vuelvan a elegir 😅")
            continue

        elif (
            (jugador1 == "piedra" and jugador2 == "tijera") or
            (jugador1 == "papel" and jugador2 == "piedra") or
            (jugador1 == "tijera" and jugador2 == "papel")
        ):
            print("Ha ganado:", nombre1)
            break

        else:
            print("Ha ganado:", nombre2)
            break

    cant_intentos += 1
    print(f"Ronda {cant_intentos} terminada")
    print("-" * 30)
  
print("Juego terminado 🎮")