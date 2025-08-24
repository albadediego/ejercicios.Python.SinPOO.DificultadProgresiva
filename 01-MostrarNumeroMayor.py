'''
Pide al usuario tres números y muestra el mayor de ellos.
'''
num1 = int(input("Introduce primer numero: "))
num2 = int(input("Introduce segundo numero: "))
num3 = int(input("Introduce tercer numero: "))

numMayor = max(num1, num2, num3)

print(f"El numero mayor es: {numMayor}")