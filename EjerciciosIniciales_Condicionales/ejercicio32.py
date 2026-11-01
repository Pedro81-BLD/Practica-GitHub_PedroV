#Cómo solucionarías con ayuda de métodos String el problema del ejercicio anterior para no distinguir entre mayúsculas y minúsculas
frase = "A quién madruga Dios ayuda."
frase_minuscula = frase.lower()

palabra1 = "madrugada"
indice1 = frase_minuscula.find(palabra1.lower())
if indice1 != -1:
    print(f"La palabra está en la frase y está en el índice {indice1}")
else:
    print("La palabra no está en la frase")

palabra2 = "Dios"
indice2 = frase_minuscula.find(palabra2.lower())
if indice2 != -1:
    print(f"La palabra está en la frase y está en el índice {indice2}")
else:
    print("La palabra no está en la frase")

palabra3 = "dios"
indice3 = frase_minuscula.find(palabra3.lower())
if indice3 != -1:
    print(f"La palabra está en la frase y está en el índice {indice3}")
else:
    print("La palabra no está en la frase")