#Realiza un programa que, al introducir una letra por teclado, aparezca por pantalla si está o no en mayúscula. Utiliza dos IF’s que establezcan True o False a la condición.
caracter = input("Introduce un carácter: ")

es_mayuscula = False
if caracter.isupper():
    es_mayuscula = True

es_minuscula = False
if caracter.islower():
    es_minuscula = True

if es_mayuscula:
    print("El carácter SÍ está en mayúscula")
elif es_minuscula:
    print("El carácter NO está en mayúscula")
else:
    print("El carácter es mayuscula ¿?")