#Con otras funciones
import random
numero_aleatorio = random.randint(1, 5)
variable1=input("Introduce un número del 1 al 5: ")

if variable1 in "12345":
    if int(variable1)==numero_aleatorio:
        print("Has acertado")
    else:
        print("Te has equivocado")
else:
    variable1=int(input("Introduce un número del 1 al 5: "))