saldoActual = 1000.00
historial = [] 

salir = False

while salir != True:
    
    print("="*10 + "Bienvenido al sistema Bancario" + "="*10)

    id_correcto = "bmv"
    password_correcto = "1234"
    intentos = 0
    sesion_iniciada = False 
    
  
    while intentos < 3:
        usuario = input("Ingrese su usuario: ")
        contraseña = input("Ingrese su contraseña: ")
        intentos += 1
        
        if (usuario == id_correcto and contraseña == password_correcto):
            print("Acceso permitido")
            sesion_iniciada = True 
            break 
        else:
            print(f"Usuario o contraseña incorrectos. Intento {intentos} de 3 ")

    if not sesion_iniciada:
        print("ACCESO DENEGADO: ha superado el número máximo de intentos.")
        salir = True 
        continue 


    while sesion_iniciada: 
        print("\n" + "="*10 + "MENÚ PRINCIPAL" + "="*10)
        print(f"Saldo Actual: {saldoActual:.2f}")
        print("1) Crédito (Depositar)")
        print("2) Débito (Retirar)")
        print("3) Ver historial")
        print("4) Cerrar Sesión y Salir")
        
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            print("-" * 5 + " Crédito " + "-" * 5)
            try:
                monto = float(input("Ingrese el monto a depositar: "))
                if monto > 0:
                    saldoActual += monto
                    historial.append(f"Crédito: +{monto:.2f}")
                    print(f"Depósito exitoso. Nuevo saldo: {saldoActual:.2f}")
                else:
                    print("El monto debe ser positivo.")
            except ValueError:
                print("Entrada inválida. Ingrese un número.")

        elif opcion == "2":
            print("-" * 5 + " Débito " + "-" * 5)
            try:
                monto = float(input("Ingrese el monto a retirar: "))
                if monto > 0 and monto <= saldoActual:
                    saldoActual -= monto
                    historial.append(f"Débito: -{monto:.2f}")
                    print(f"Retiro exitoso. Nuevo saldo: {saldoActual:.2f}")
                elif monto > saldoActual:
                    print("Saldo insuficiente.")
                else:
                    print("El monto debe ser positivo.")
            except ValueError:
                print("Entrada inválida. Ingrese un número.")

        elif opcion == "3":
            print("-" * 5 + " Historial de Transacciones " + "-" * 5)
            if historial:
                for transaccion in historial:
                    print(f"- {transaccion}")
            else:
                print("Aún no hay transacciones.")
            
        elif opcion == "4":
            sesion_iniciada = False 
            salir = True 
            print("Cerrando sesión. ¡Hasta pronto!")
            
        else:
            print("Opción no válida. Intente de nuevo.")
            

print("\nSistema bancario terminado.")