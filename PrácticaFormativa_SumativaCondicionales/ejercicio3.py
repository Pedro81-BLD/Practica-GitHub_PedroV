'''Una empresa de alquiler de bicicletas quiere comprobar si un cliente puede alquilar una bicicleta eléctrica.
Crea un programa que solicite al usuario:
Su edad.
Si dispone de carnet de conducir (responder S/N).
Si tiene una tarjeta de socio de la empresa (responder S/N).
Para poder alquilar una bicicleta se deben cumplir las siguientes condiciones:
Tener al menos 18 años.
Además, debe cumplir una de estas dos condiciones:
o Disponer de carnet de conducir.
o Tener una tarjeta de socio de la empresa.
El programa debe:
1.Solicitar los tres datos y guardarlos en las variables correspondientes.
2.Comprobar si el cliente tiene la edad mínima necesaria.
3.Comprobar si dispone de carnet de conducir o tiene una tarjeta de socio.
4.Mostrar «Puede alquilar la bicicleta» si cumple todos los requisitos.
5.Si no puede alquilarla, mostrar un mensaje indicando el motivo:
o «No puede alquilar: edad insuficiente».
o «No puede alquilar: no cumple los requisitos adicionales».
Importante: utiliza operadores lógicos (and, or) y estructuras condicionales (if, elif, else). Las respuestas S y N deben admitirse tanto en mayúsculas como en minúsculas.'''

edad = int(input("Introduce tu edad: "))
carnet_de_conducir = input("¿Tienes carnet de conducir (S/N)?: ")
tarjeta_de_socio_de_empresa = input("¿Tienes tarjeta de socio de empresa (S/N)?: ")

carnet_de_conducir_sin_espacios = carnet_de_conducir.strip()
carnet_de_conducir_limpio = carnet_de_conducir_sin_espacios.lower()
tarjeta_de_socio_de_empresa_sin_espacios = tarjeta_de_socio_de_empresa.strip()
tarjeta_de_socio_de_empresa_limpio = tarjeta_de_socio_de_empresa_sin_espacios.lower()

if edad>=18 and (carnet_de_conducir_limpio=="s" or tarjeta_de_socio_de_empresa_limpio=="s"):
    print("Puede alquilar la bicicleta")
else:
    if edad<18:
        print("No puede alquilar: edad insuficiente")
    elif carnet_de_conducir_limpio!="s" and tarjeta_de_socio_de_empresa_limpio!="s":
        print("No puede alquilar: no cumple los requisitos adicionales")