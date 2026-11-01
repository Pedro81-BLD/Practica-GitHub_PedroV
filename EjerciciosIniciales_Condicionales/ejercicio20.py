#A partir del ejercicio anterior, forzar que el usuario solo pueda introducir por teclados números entre 0 y 10
num1 = int(input("Intoruduce un número del 1 a 10: "))
num2 = int(input("Intoruduce otro número del 1 al 10: "))

if num1<=10 and num1>=1 and num2<=10 and num2>=1:
      print("Los números están dentro del rango admitido")
elif num1==num2:
    print("Ambos números son inguales")
elif num1<num2:
        print(f"El número {num2} es mayor que el número {num1}")
elif num1>num2:
        print(f"El número {num1} es mayor que el número {num2}")
else:
    print("Uno o los dos números no está dentro del rango admitido")