#Programa un código que permita contar el número de vocales de la siguiente frase: No hay mal que dure cien años
frase = "No hay mal que dure cien años".lower()

num_a = frase.count("a")
num_e = frase.count("e")
num_i = frase.count("i")
num_o = frase.count("o")
num_u = frase.count("u")

print(f"El número de 'a' en la frase es de {num_a}")
print(f"El número de 'e' en la frase es de {num_e}")
print(f"El número de 'i' en la frase es de {num_i}")
print(f"El número de 'o' en la frase es de {num_o}")
print(f"El número de 'u' en la frase es de {num_u}")