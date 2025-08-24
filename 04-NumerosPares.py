'''
Solicita un número y muestra todos los números pares desde 0 hasta ese número.
'''
num = int(input("Dime un numero: "))

for par in range(0, num+1, 2):
    print(par)