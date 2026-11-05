respuesta=input("Introduce una letra: ")
if respuesta.isnumeric()==False:
    if respuesta.isupper():
        print("Es mayúscula")
    else:
        print("es minúscula")
else:
    print("El valor introducido no es una letra")