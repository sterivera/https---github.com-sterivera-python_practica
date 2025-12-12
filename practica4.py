
temperaturas = [22.5, 18.0, 25.3, 19.8, 23.1]

fahrenheit = [round(t * 9/5 + 32, 1) for t in temperaturas]
print(f"Fahrenheit: {fahrenheit}")

altas = [t for t in temperaturas if t > 22]
print(f"Temperaturas altas: {altas}")

altas = [t for t in temperaturas if t < 22]
print(f"Temperaturas bajas: {altas}")