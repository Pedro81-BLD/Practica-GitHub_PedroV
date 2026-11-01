#Un programa utilizando todos los operadores aritméticos
num1=int(input("Introduce un número: "))
num2=int(input("Introduce otro número: "))

print(f"La suma de ambos valores es {num1+num2}")
print("La resta de ambos valores es", num1-num2)
print("El producto de ambos valores es", num1*num2)
print("La división entera del primer valor entre el segundo es", num1//num2)
print("El resto del primer valor entre el segundo es", num1%num2)
print("El primer número elevado al segundo es", num1**num2)

#Un programa que utilice elementos de librería math y métodos de redondeo
import math
radio=float(input("Introduce el radio de la circumferéncia: "))

longitud=radio*2*math.pi
area=radio**2*math.pi

print(f"La longitud de la circumferéncia es: {longitud:.2f}")
print("El área de la circumferéncia es", round(area, 2))

#Programa que calcule si un número es positivo, negativo o 0 y si es par o impar
num=float(input("Introduce un número: "))

if num>0:
    print("El número es positivo")
elif num==0:
    print("El número es igual a 0")
else:
    print("El número es negativo")
if num%2==0:
    print("El número es par")
else:
    print("El número es impar")

#Programa para calcular área y volumen de un cilindro y uso de condicionales
import math
radio1=float(input("Introduce el radio del cilindro: "))
altura1=float(input("Introduce la altura del cilindro: "))

area1=2*math.pi*radio1*(radio1+altura1)
volumen1=math.pi*radio**2*altura1

print("El área del cilindro es:", round(area, 2))
print(f"El volumen del cilindro es: {volumen1:.2f}")

if volumen1>=500:
    print("Volumen elevado")
else:
    print("Volumen moderado")