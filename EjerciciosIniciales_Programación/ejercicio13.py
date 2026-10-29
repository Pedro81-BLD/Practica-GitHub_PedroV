#Realiza un programa que, a partir introducir el lado de un cubo, presente por pantalla el área y para calcular el volumen utiliza el operador de exponente.
lado_cubo = int(input("Introduce el lado del cubo: "))

print("El área del cubo es:", lado_cubo ** 2 * 6)
print("El volumen del cubo es:", lado_cubo ** 3)