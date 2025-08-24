'''
Pide un número decimal y redondea el resultado a dos decimales.
'''
num = float(input("Dime un numero decimal: "))

numFormateado = round(num, 2)

print(f"Numero formateado: {numFormateado}")
print(f"Numero formateado forma 2: {num:.2f}")