'''Un parque de atracciones ha creado una promoción especial. Cada visitante recibe un número aleatorio que determina el tipo de premio que puede conseguir.
Crea un programa que realice el siguiente sorteo.
El programa debe:
1.
Añadir comentarios que expliquen brevemente las partes principales del código.
2.
Generar un número aleatorio entre 1 y 100, ambos incluidos.
3.
Solicitar al visitante su edad.
4.
Comprobar que el dato introducido es un número. Si no lo es, mostrar un mensaje de error.
5.
Comprobar que la edad está comprendida entre 1 y 100 años. Si no está dentro de ese intervalo, mostrar un mensaje de error.
6.
Si los datos son correctos, mostrar el número obtenido en el sorteo.
7.
Según el número generado, asignar un premio siguiendo estas condiciones:
o
Del 1 al 10: premio especial (entrada gratuita).
o
Del 11 al 30: premio de un descuento del 50 %.
o
Del 31 al 60: premio de un descuento del 20 %.
o
Del 61 al 100: no ha conseguido ningún premio.
8.
Mostrar el premio correspondiente.
Importante: no es necesario repetir el sorteo ni permitir nuevos intentos. No debes utilizar bucles ni listas.'''

#Aquí he generado un número aleatorio
import random
numero_aleatorio = random.randint(1, 100)

#Aquí pido la edad
edad = input("Introduce tu edad: ")

#Compruebo que la edad es un dígito
if edad.isdigit() == True:
    edad = int(edad)

    #Compruebo que la edad es un número entre 1 y 100
    if edad>=1 and edad<=100:

        #Compruebo cada tipo de premio y los muestro por pantalla
        if numero_aleatorio>=1 and numero_aleatorio<=10:
            print("¡Premio especial! Entrada gratuita")
        elif numero_aleatorio<=30:
            print("Premio de un descuento del 50%")
        elif numero_aleatorio<=60:
            print("Premio de un descuento del 20%")
        else:
            print("No ha conseguido ningún premio")

    #Devuelvo mensajes de error
    else:
        print("Error: la edad debe estar entre 1 y 100 años")
else:
    print("Error: la edad introducida no es un número")