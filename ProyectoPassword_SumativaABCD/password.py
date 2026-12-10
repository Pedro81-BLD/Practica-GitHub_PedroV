# En aquestes primeres 11 línies només imprimeixo per pantalla a l'usuari totes les condicions que ha de complir la contrasenya.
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

# En aquesta línia demano a l'usuari que introdueixi una paraula clau i la guardo a la variable password.
password = input("Introdueix una paraula clau: ").strip()

# En aquestes 4 línies mesuro la longitud de la contrasenya (variable password) amb la funció len(); si la longitud de la contrasenya (guardada a la variable longitud_password) és incorrecta, el programa mostra el missatge d'error i acaba la validació, i si és correcta, comença la validació de tots els caràcters.
longitud_password = len(password)
if longitud_password>8 or longitud_password<6:
    print(f"Error, el password té una longitud de {longitud_password} caràcters i no compleix els requisits.")
    exit()

# En aquesta línia creo la variable errors buida per anar afegint tots els errors (amb +=) que l'usuari ha comès a la contrasenya.
errors = ""

# En aquests condicionals sempre repeteixo la mateixa estructura: per a cada posició o índex (del 0 al 5), on p - 1 = i, si la condició no es compleix, afegeixo un missatge d'error a la variable errors i continua la validació; si la condició es compleix, la validació continua sense cap canvi.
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

# En aquestes quatre línies valido els caràcters de la posició 7 i 8, si n'hi ha. En les dues primeres línies comprovo si hi ha caràcter 7 i el valido amb la mateixa estructura que les anteriors. En la tercera i la quarta línia comprovo si hi ha caràcter 8 i el valido amb la mateixa estructura que les anteriors. En cas que no hi hagi cap de les dues posicions, la validació continua amb les últimes línies (mostrar els errors).
if longitud_password >= 7 and password[6] not in "&/#":
    errors += "Error en el caràcter 7. "

if longitud_password >= 8 and password[7] not in "012345":
    errors += "Error en el caràcter 8. "

# En aquestes quatre línies comprovo si la variable errors és buida o no. Si està buida, es mostra un missatge dient que el format de la contrasenya és correcte. Si té algun valor (els errors acumulats), es mostren tots i s'acaba la validació del programa.
if errors == "":
    print("El format del PASSWORD és correcte.")
else:
    print(f"{errors}")