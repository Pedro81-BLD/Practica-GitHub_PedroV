'''Una tienda online utiliza códigos para identificar sus productos. Estos códigos pueden 
contener letras, números y guiones. Crea un programa que solicite al usuario un código de 
producto. 
El programa debe: 
1. Eliminar los posibles espacios al principio y al final del código. 
2. Mostrar el código completamente en mayúsculas. 
3. Mostrar el código completamente en minúsculas. 
4. Mostrar cuántos caracteres tiene el código, sin contar los espacios exteriores. 
5. Comprobar cuántas veces aparece el carácter ‘-‘ en el código. 
6. Comprobar si el código contiene la palabra TEC (sin distinguir entre mayúsculas y 
minúsculas). 
7. Comprobar si el código termina en los números «25». Mostrar un mensaje indicando 
si pertenece a la colección de 2025 o no.'''

codigo_identificacion = input("Introduce el código de identificación: ")

codigo_limpio = codigo_identificacion.strip()


codigo_mayusculas = codigo_limpio.upper()
codigo_minusculas = codigo_limpio.lower()
longitud_codigo = len(codigo_limpio)
veces_guion = codigo_limpio.count("-")

print("Mayúsculas:", codigo_mayusculas)
print("Minúsculas:", codigo_minusculas)
print("Caracteres:", longitud_codigo)
print("Guiones:", veces_guion)

if codigo_mayusculas.find("TEC") != -1:
    print("Contiene TEC: Sí")
else:
    print("Contiene TEC: No")

if codigo_limpio.endswith("25"):
    print("Colección 2025: Sí")
else:
    print("Colección 2025: No")