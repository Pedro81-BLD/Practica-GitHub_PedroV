#Corrige los errores del siguiente código y comprueba que se ejecuta correctamente
'''1var=float(input("Introduce el peso: ")) 
2var=(input("Introduce la altura: ")) 
var_imc==1var / 2var**2 
print("Si pesas {1Var} kilos y mides {2var}, tu IMC es:", var_imc) 
if var_imc>25 
        print("Hay sobrepeso") 
else: 
        print("Estás dentro de los parámetros normales")'''

#Corregido
peso = float(input("Introduce el peso en kg: "))
altura = float(input("Introduce la altura en m: "))
imc = peso / (altura ** 2)

print(f"Si pesas {peso} kilos y mides {altura}, tu IMC es: {imc}")

if imc>25: 
    print("Hay sobrepeso") 
else: 
    print("Estás dentro de los parámetros normales")