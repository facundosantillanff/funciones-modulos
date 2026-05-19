
from entradas__ import get_int, get_float, get_string


print("--- TEST FINAL DE MÓDULOS ---")


edad = get_int("Ingrese edad (18-99): ", "Error: Edad fuera de rango", 18, 99, 3)
print(f"Resultado Entero: {edad}")


precio = get_float("Ingrese precio (10.5 a 100.0): ", "Error: Precio inválido", 10.5, 100.0, 3)
print(f"Resultado Float: {precio}")


nombre = get_string("Ingrese nombre (3 a 10 letras): ", "Error: Largo incorrecto", 3, 10, 3)
print(f"Resultado String: {nombre}")