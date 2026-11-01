#Programa que calcula una ecuación de segundo grado. Controla que el valor de la raíz cuadrada no de un valor negativo.
import math
a = float(input("Introduce el término a: "))
b = float(input("Introduce el término b: ")) 
c = float(input("Introduce el término c: "))

if a == 0:
    print("El término a no puede ser 0 ya que sino no es una ecuación de segundo grado")
else:
    discriminante = b**2 - 4 * a * c
    if discriminante < 0:
        print("Error: La raíz cuadrada es negativa. La ecuación no tiene soluciones reales.")
    else:
        resultado1 = (-b + math.sqrt(discriminante)) / (2 * a)
        resultado2 = (-b - math.sqrt(discriminante)) / (2 * a)

        print(f"El primer resultado es {resultado1}")
        print(f"El segundo resultado es {resultado2}")