saldoActual = 1000.00

salir = False



while salir != True:
    

    print("="*10 + "Bienvenido al sistema Bancario" + "="*10)

    id_correcto = "bmv"
    password_correcto = "1234"
    intentos = 0
    while intentos < 3:
        usuario = input("Ingrese su usuario: ")
        contraseña = input("Ingrese su contraseña: ")
        intentos += 1
        if (usuario == id_correcto and contraseña == password_correcto):
            print("Acceso permitido")
            
            break
         
        else:
             print(f"Usuario o contraseña incorrectos. intento {intentos} de 3 ")


    else:
        intentos < 3
        print("ACCESO DENEGADO: ha superado el numero maximo de intentos.")
        break


else:
        print("="*10 + "MENÚ PRINCIPAL" + "="*10)
        print("1) Credito")
        print("2) Debito")
        print("3) Ver historial")
        print("4) salir")








       

# password_correcto = "hola123"
# intentos = 0
# while intentos < 3:
#     password = input("Ingresa la contraseña: ")
#     intentos += 1
#     if password == password_correcto:
#         print("¡Acceso permitido!")
#         break
        
#     else:
#         print("Has agotado los intentos")
