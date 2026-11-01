#Repite el programa número 23 pero en esta ocasión utilizando operadores lógicos.
nota = float(input("Introduce tu nota: "))

if nota <= 10 and nota >= 0:
    if nota < 5:
        print("Insuficiente")
    elif nota >= 5 and nota < 6.5:
        print("Satisfactorio")
    elif nota >= 6.5 and nota < 8.5:
        print("Notable")
    elif nota >= 8.5 and nota <= 10:
        print("Excelente")
else:
    print("Debes introducir un rango correcto (entre 0 y 10)")