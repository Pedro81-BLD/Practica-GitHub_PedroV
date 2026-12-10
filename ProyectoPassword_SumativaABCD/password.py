print("INSTRUCCIONS")
print("La teva contrasenya ha de tenir una longitud entre 6 i 8 caràcters (ambdós inclosos).")
print("Forçar els següents valors segons la posició indicada:")
print("Posició 1: número major o igual que 1 i menor o igual que 5")
print("Posició 2: una lletra minúscula.")
print("Posició 3: una lletra majúscula.")
print("Posició 4: un dels següents símbols *, _, @.")
print("Posició 5: una lletra minúscula.")
print("Posició 6: un número major o igual que 6 i menor o igual que 9.")
print("Posició 7: un dels següents símbols &, /, #.")
print("Posició 8: un número menor o igual que 5.")

password = input("Introdueix una paraula clau: ")

longitud_password = len(password)
if longitud_password>8 or longitud_password<6:
    print(f"Error, el password té una longitud de {longitud_password} caràcters i no compleix els requisits.")
    exit()

errors = ""

if password[0] not in "12345":
    errors += "Error en el caràcter 1. "

if not password[1].islower():
    errors += "Error en el caràcter 2. "

if not password[2].isupper():
    errors += "Error en el caràcter 3. "

if password[3] not in "*_@":
    errors += "Error en el caràcter 4. "

if not password[4].islower():
    errors += "Error en el caràcter 5. "

if not password[5] in "6789":
    errors += "Error en el caràcter 6. "

if longitud_password >= 7 and password[6] not in "&/#":
    errors += "Error en el caràcter 7. "

if longitud_password >= 8 and password[7] not in "012345":
    errors += "Error en el caràcter 8. "

if errors == "":
    print("El format del PASSWORD és correcte.")
else:
    print(f"{errors}")