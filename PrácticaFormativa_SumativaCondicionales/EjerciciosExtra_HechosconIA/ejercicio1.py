'''Un gimnasio quiere comprobar si un usuario puede reservar una pista de pádel hoy. Crea un programa que solicite al usuario:

Su edad (número entero).

Si tiene cuota activa (responder S o N).

Si dispone de bono de invitado (responder S o N).

Para poder reservar la pista se deben cumplir estas condiciones:

Tener al menos 16 años.

Además, cumplir al menos una de estas dos condiciones:

Tener cuota activa.

Disponer de bono de invitado.

El programa debe:

Solicitar los tres datos y limpiar espacios en blanco al principio y al final (y admitir S y N tanto en mayúsculas como en minúsculas).

Comprobar que los datos sean válidos antes de operar: que la edad sea un número entero positivo (isdigit() y mayor que 0) y que las respuestas de cuota y bono sean "s" o "n". Si no lo son, mostrar un mensaje de error claro y no continuar.

Si los datos son válidos, comprobar si cumple las condiciones de reserva:

Si cumple todo: mostrar "Reserva confirmada".

Si no puede reservar: mostrar "No puede reservar: edad insuficiente" si tiene menos de 16 años, o "No puede reservar: falta cuota o bono" si tiene 16 años o más pero no cumple ninguno de los dos requisitos adicionales.'''

edad = input("Introduce tu edad: ")
cuota = input("Tienes cuota activa (S/N): ").strip()
bono = input("Dispones de bono (S/N): ").strip()

cuotalimpia = cuota.upper()
bonolimpio = bono.upper()

if edad.isdigit() == True:
    edad = int(edad)
    if (cuotalimpia != "S" and cuotalimpia != "N") or (bonolimpio != "S" and bonolimpio != "N"):
        print("Error: debes contestar S/N")
    elif edad>=16:
        if cuotalimpia == "S" or bonolimpio == "S":
            print("Reserva confirmada")
        else:
            print("No puedes reservar: falta cuota o bono")
    else:
        print("No puedes reservar: edad insuficiente")
else:
    print("La edad debe ser un número")