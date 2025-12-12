carrito = {
    "prod1": {"nombre":"lapto", "precio": 1200, "cantidad":1},
    "prod2": {"nombre":"lapto2", "precio": 200, "cantidad":5}
}

total = 0

for prod, detalle in carrito.items():  # se puede utilizar _ en vez de prod python la acepta por que necesita un valor para el detalle python lo acepta
    total += detalle["precio"] * detalle["cantidad"]

    if total != 0:
        print("Existe total")

        if total > 20:
            print("mayor que $20")

print(total)

edad = 20
ingresos = 2000
# Condicional simple
if edad >= 18:
    print("Eres mayor de edad")
# if-else
if ingresos >= 1500:
    print("Califica para el crédito")
else:
    print("No califica para el crédito")
# if-elif-else
if edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
elif edad < 65:
    categoria = "Adulto"
else:
    categoria = "Mayor"
print(f"Categoría: {categoria}")
# Condicionales anidados
if edad >= 18:
    if ingresos >= 2000:
        print("Crédito aprobado")
    else:
        print("Crédito denegado por ingresos")
else:
    print("No eres mayor de edad")