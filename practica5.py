lista_estudiantes = []
lista_asignatura = []
lista_matriculados = []

estudiante = {"cedula":"" , "nombre":"" , "edad":0 , "direccion":""}
asignatura = {"codigo":"" , "nombre":""}
matricula = {"cedula_est":"" , "codig_asignatura":""}

salir = False

def val_cedula(cedula):

    if len(cedula) != 10 and not cedula.isdigit():
        return False


    provincia = int(cedula[:2])
    tercer_digito = int(cedula[2])  #0 . 1 . 2

    if provincia  < 1 and provincia > 24  and tercer_digito > 5:
        return False
    
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    vericador = int(cedula[9])
    suma = 0

    for i in range(9):

        valor = int(cedula[i]) * coeficientes[i]
        suma += (valor - 9) if valor >= 10 else valor

        
        
    residuo = suma % 10
    resultado = 0 if residuo == 0 else 10 - residuo
    return resultado == vericador

while salir!= True:

    print("1) Add Estudiante")
    print("2) Add Asignatura")
    print("3) Matricula ")
    print("4) Listar Estudiantes")
    print("5) Listar Asignaturas")
    print("6) Ver Matricula")
    print("7) Salir")

    opcion = input("Ingresa una opcion: ")
    if opcion == "1":
         #pedir datos al usuario
        cedula = input("Ingresa tu cedula: " )
        if val_cedula(cedula):
            nombre = input("Ingresa tu nombre: " )
            edad = input("Ingresa tu edad: " )
            direccion = input("Ingresa tu direccion: ")
            # asignando los datos al diccionario llamado estusiante
            estudiante["cedula"] = cedula
            estudiante["nombre"] = nombre
            estudiante["edad"] = edad
            estudiante["direccion"] = direccion
            #guardar al estudiante en la lista de estudiantes
            lista_estudiantes.append(estudiante)
        else:
            print("La cedula es incorrecta")

    if opcion == "2":
         #pedir datos al usuario
        codigo = input("Ingresa el codigo de la asignatura: " )
        nombre = input("Ingresa el nombre de la asignatura: " )
         #asignando datos al diccionario llamado asignatura
        asignatura["codigo"] = codigo
        asignatura["nombre"] = nombre
         #guardar la signatura  en la lista de asignaturas
        lista_asignatura.append(asignatura)

    elif opcion == "3":
         #
        cedula = input("Ingresa la cedula del estudiante: " )
        nombre = input("Ingresa el codigo de la asignatura: " )

        matricula["cedula_est"] = cedula
        matricula["codig_asignatura"] = codigo

        lista_matriculados.append(matricula)

    elif opcion == "4":
        for estudiante in lista_estudiantes:
            print(estudiante)
    elif opcion == "5":
        for asignatura in lista_asignatura:
            print(asignatura)
    elif opcion == "6":
        for matricula in lista_matriculados:
            print(matricula)
    elif opcion == "7":
        salir = True
        print("Sistema Finalizado")
    else:
        print("Opcion Incorrecta")