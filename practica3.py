
# """ frutas = ["manzana", "pera", "naranja"]
# for fruta in frutas:
#     print(fruta)

# for i, fruta in enumerate(frutas):
#  print(f"{i}: {fruta}") 

# persona = {"nombre": "Juan", "edad": 30, "ciudad": "Barcelona"}
# for clave, valor in persona.items():
#  print(f"{clave}: {valor}")

# for numero in range(5): 
#  print(numero)
#  """

contador = 0
while contador < 5:
    print(contador)
    contador += 1

password_correcto = "hola123"
intentos = 0
while intentos < 3:
    password = input("Ingresa la contraseña: ")
    intentos += 1
    if password == password_correcto:
        print("¡Acceso permitido!")
        break
        
    else:
        print("Has agotado los intentos")

