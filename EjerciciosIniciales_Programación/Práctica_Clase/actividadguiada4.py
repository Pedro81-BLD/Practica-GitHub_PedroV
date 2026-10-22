#el usuario introduzca un número por teclado del 1 al 10 y el ordenador piensa un número al azar y que el usuario intente adivinar el número y el ordenador le diga
import random
numero_aleatorio = random.randint(1, 5)
variable1=int(input("Introduce un número del 1 al 5: "))

if variable1>=1 and variable1<=5:

    if variable1==numero_aleatorio:
        print("Has acertado")
    else:
        print("Te has equivocado")
else:
    variable1=int(input("Introduce un número del 1 al 5: "))


#Con otras funciones
import random
numero_aleatorio = random.randint(1, 5)
variable1=int(input("Introduce un número del 1 al 5: "))

if variable1 in "12345":

    if int(variable1)==numero_aleatorio:
        print("Has acertado")
    else:
        print("Te has equivocado")
else:
    variable1=int(input("Introduce un número del 1 al 5: "))