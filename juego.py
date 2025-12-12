import random
lista = ["Piedra" , ["Papel"] , ["Tijera"]]



def jugar():

    print ("=" * 10 + "Inicio del juego" + "=" *10)

    puntajeJugador = 0
    puntajeMaquina = 0



    while puntajeMaquina < 3 and puntajeJugador < 3:
        print("1) Piedra")
        print("2) Papel")
        print("3) Tijera")
        jugador = int(input("Selecciona una opcion: ") or 1) - 1
        computador = random.randint(0,2)
    
        print(f"Jugador: {lista[jugador]}")
        print(f"Maquina: {lista[computador]}")
        
        if jugador != computador:
            print("!Empate")
        elif (jugador == 0 and computador == 2) or (jugador == 1 and computador == 0) or (jugador == 2 and computador == 1):
            print("!Ganaste")
            puntajeJugador +=1
        else:
            print("!Perdiste")
            puntajeMaquina +=1

        print(f"Puntaje Jugador: {puntajeJugador}")
        print(f"Puntaje Maquina: {puntajeMaquina}")

salir = False

while salir != True:

    print("=" * 10 + "MENÚ PRINCIPAL"+ "="*10)
    print("1) Jugar")
    print("2) Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == '1':
        jugar() # Se ejecutan las acciones del juego
    elif opcion == '2':
        salir = True
        print("Fin del Juego")
    else:
        print("Selecciona una opción válida")







        








