contador = 0

while contador < 3:
    print(f"Iteración número {contador}")
    contador += 1

# Bucle for range
# range(3) genera una secuencia: 0, 1, 2
print("Inicio del bucle FOR:")
rangeO = range(3, 10)
print(type(rangeO))
for i in range(3):
 print(f"Paso {i}")

# Ejemplo de continue (imprimir solo impares)
for numero in range(1, 6):
 print(f"Numero de entrada: {numero}")
 if numero % 2 == 0: # Si el número es par (el resto al dividir por 2 es 0)
    continue # Saltar a la siguiente iteración
 print(f"Impar: {numero}")
