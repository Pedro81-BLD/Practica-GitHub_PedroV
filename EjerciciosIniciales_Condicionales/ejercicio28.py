#Mejora el programa anterior para controlar también la introducción de símbolos. Utiliza elif.
caracter = input("Introduce un carácter: ")

es_mayuscula = False
if caracter.isupper():
    es_mayuscula = True

es_minuscula = False
if caracter.islower():
    es_minuscula = True

es_numero = False
if caracter.isdigit():
    es_numero = True

if es_mayuscula:
    print("El carácter SÍ está en mayúscula")
elif es_minuscula:
    print("El carácter NO está en mayúscula")
elif es_numero:
    print("El carácter introducido es un número")
else:
    print("El carácter es un dígito")