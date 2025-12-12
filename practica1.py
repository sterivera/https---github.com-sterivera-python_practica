# nombre = "Steven Rivera"

# print(f"El nombre es: {nombre}")

# print(type(nombre))

#mixto = [ 1 , "texto" , 3.14 , True ]

#ultimo_lista = mixto[-1]

#print(f"El ultimo es: {ultimo_lista}")

# listas o arreglos

mixto = [ 1 , "texto" , 3.14 , True ]

print(mixto[1])
print(mixto[3])

mixto[2] = 3.1
print(mixto[2])

mixto.append("nuevo al final") #inserta al final
print(mixto)

mixto.insert(1, False) #inserta al inicio
print(mixto)

mixto.remove("texto") # elimina por la variable
print(mixto)

del mixto[2]  #elimina por la posicion deseada
print(mixto)

mixto.pop()   #elimina la ultima posicion
print(mixto)

# mixto.remove("hola") #error valor no esta en la lista
# print(mixto)

# tuplas son con parentesis

coordenadas = (10 , 20)
print(coordenadas)

# #ejemplo de error no se puede modificar
# coordenadas[0] = 9
# print(coordenadas)

x , y = coordenadas
print(x)
print(y)

print(f"variables {x}  {y}")


#conjuntos - elimina los numeros duplicadfos son con llaves
numeros = {1 , 2 , 3 , 4 , 5 , 5} 
print(numeros)

#crear diccionario
persona = {
    "nombre" : "Steven Rivera",
    "edad" : 23,
    "direccion" : "Machala",
    "estado" : True
}

print(persona.get("genero" , "No Especificado"))

persona["genero"] = "Masculino"

print(persona)


#eliminar
del persona ["genero"]
persona.pop("estado")

print(persona)

# interar

for clave, valor in persona.items():
    print(f"clave: {clave}, valor : {valor}")