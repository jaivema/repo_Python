# LAMBDA: También conocido como Función Anónima
# Sintaxis: lambda argumentos: expresión
# Función normal
def duplicar(n):
    return n * 2


# La misma lógica con lambda
duplicar_lambda = lambda n: n * 2
print(duplicar(5))          # Salida: 10
print(duplicar_lambda(5))   # Salida: 10




## MAP, FILTER Y LIST COMPREHENSION ################


# map(): Aplica una función a cada elemento de una secuencia.
numeros = [1, 2, 3, 4, 5]

# Usando map y una lambda para duplicar cada número
numeros_duplicados_map = map(lambda x: x * 2, numeros)
print(list(numeros_duplicados_map))  # Salida: [2, 4, 6, 8, 10]

# La forma más "Pythonica" y legible: 
# List Comprehension, 
# se instancia entre corchetes []
numeros_duplicados_lc = [x * 2 for x in numeros]
print(numeros_duplicados_lc)  # Salida: [2, 4, 6, 8, 10]



# filter(): Filtra una secuencia,
# dejando solo los elementos que cumplen
# una condición.
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Usando filter y una lambda para obtener solo los números pares
numeros_pares_filter = filter(lambda x: x % 2 == 0, numeros)
print(list(numeros_pares_filter))  # Salida: [2, 4, 6, 8, 10]
# La forma Pythonica: List Comprehension con un 'if'
numeros_pares_lc = [x for x in numeros if x % 2 == 0]
print(numeros_pares_lc)  # Salida: [2, 4, 6, 8, 10]
