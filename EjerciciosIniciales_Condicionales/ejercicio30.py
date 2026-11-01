#Realiza un programa que controle si la longitud de una frase introducida por teclado es igual, menor o mayor de 11 caracteres. Utiliza elif
frase = input("Introduce una frase o palabra: ")

longitud = len(frase)

if len==11:
    print(f"La frase tiene 11 caracteres")
elif len<11:
    print(f"La frase tiene menos de 11 caracteres")
else:
    print(f"La frase tiene más de 11 caracteres")
