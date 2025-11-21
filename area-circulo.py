
import math
#1. Solicite al usuario el radio del círculo.

radio = float(input("Por favor, ingrese el radio del círculo: "))

#2. Calcular el área del círculo utilizando fórmula area = π * radio^2

area = math.pi * (radio**2)

#3. Mostrar al usuario el área calculada.

print("El área del círculo con radio", radio, "es: ", area)
