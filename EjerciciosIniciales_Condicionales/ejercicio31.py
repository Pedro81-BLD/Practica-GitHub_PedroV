#Asigna a una variable de texto la siguiente frase: A quién madruga Dios ayuda. Comprueba si existen las siguientes palabras mostrando por pantalla la posición de su índice.
frase = "A quien madruga Dios le ayuda"

palabra1 = "madruga"
indice1 = frase.find(palabra1)
if indice1 !=-1:
    print(f"La palabra está en la frase y está en el índice {indice1}")
else:
    print("La palabra no está en la frase")

palabra2 = "Dios"
indice2 = frase.find(palabra2)
if indice2 !=-1:
    print(f"La palabra está en la frase y está en el índice {indice2}")
else:
    print("La palabra no está en la frase")

palabra3 = "dios"
indice3 = frase.find(palabra3)
if indice3 !=-1:
    print(f"La palabra está en la frase y está en el índice {indice3}")
else:
    print("La palabra no está en la frase")