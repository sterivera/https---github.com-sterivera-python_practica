calificaciones = [] #4 0 1 2 3 "HOLA" ""

salir = False

def valNota(calificacion):
    return calificacion > 0 and calificacion <= 10

def valPos(pos):
    return pos >= 0 and pos < len(calificaciones)

def existenNotas():
    return len(calificaciones) > 0

def valNumero(calificacion):
    if calificacion.replace(".","",1).isdigit():
        return calificacion
    else:
        return "0"

while salir != True:

    print("="*10 + "MENÚ DEL SISTEMA" + "="*10)
    print("1) Ingresar calificaciones")
    print("2) Modificar calificaciones")
    print("3) Ver calificaciones")
    print("4) Calificación máxima")
    print("5) Calificación mínima")
    print("6) Metricas")
    print("7) Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        print("="*10 + "OPCIÓN 1" + "="*10)
        calificacion = float(valNumero(input("Ingresa la calificación: ")) or 0)
        if valNota(calificacion) == False:
            print("La calificación no cumple el formato > 0 y <= 10")
        else:
            calificaciones.append(calificacion)

    elif opcion == "2":
        print("="*10 + "OPCIÓN 2" + "="*10)
        if existenNotas():
            
            pos = int(valNumero(input("Ingresa la posición a editar: ")) or 0)
            if valPos(pos):
                calificacion = float(valNumero(input("Ingresa la calificación a editar: ")) or 0)

                if valNota(calificacion) == False:
                    print("La calificación no cumple el formato > 0 y <= 10")
                else:
                    calificaciones[pos] = calificacion
            else:
                print("La posición de la calificación a editar no existe")
        else:
            print("Debes ingresar almenos una calificación")

    elif opcion == "3":
        print("="*10 + "OPCIÓN 3" + "="*10)
        for i in range(len(calificaciones)):
            print(f"posicion: {i} -> Calificación: {calificaciones[i]}")

    elif opcion == "4":
        print("="*10 + "OPCIÓN 4" + "="*10)
        if existenNotas():
            maximo = max(calificaciones)
            print(f"La nota máxima es {maximo}")
        else:
            print("Debes ingresar almenos una calificación")

    elif opcion == "5":
        print("="*10 + "OPCIÓN 5" + "="*10)
        if existenNotas():
            minimo = min(calificaciones)
            print(f"La nota mínima es {minimo}")
        else:
            print("Debes ingresar almenos una calificación")

    elif opcion == "6":
        print("="*10 + "OPCIÓN 6" + "="*10)
        if existenNotas():
            maximo = max(calificaciones)
            minimo = min(calificaciones)
            total = len(calificaciones)
            suma = sum(calificaciones)
            promedio = suma / total
            print(f"La nota máxima es: {maximo}")
            print(f"La nota mínima es: {minimo}")
            print(f"La suma de las notas es: {suma}")
            print(f"El total de notas es: {total}")
            print(f"El promedio es: {promedio}")
        else:
            print("Debes ingresar almenos una calificación")

    elif opcion == "7":
        salir = True
        print("¡Saliste del sistema!")
    else:
        print("La opción no existe")