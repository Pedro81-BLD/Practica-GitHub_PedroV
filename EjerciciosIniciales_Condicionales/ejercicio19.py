#Programa que introduzca dos números y devuelva cuál de los dos es mayor, menor o son iguales.
num1 = int(input("Intoruduce un número: "))
num2 = int(input("Intoruduce otro número: "))

if num1==num2:
    print("Ambos números son inguales")
else:
    if num1<num2:
        print(f"El número {num2} es mayor que el número {num1}")
    else:
        print(f"El número {num1} es mayor que el número {num2}")