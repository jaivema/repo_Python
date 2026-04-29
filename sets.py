# SETS
# : son colecciones de elementos únicos, no permiten duplicados (simplemente se ignoran sin producir error)
s = {1, 2, 3, 10, 5, 7}
s.add(4)  # Agregar un elemento
s.remove(2)  # Eliminar (error si no existe)
s.discard(10)  # Eliminar sin error si no existe
s.pop()  # Elimina un elemento aleatorio
print(s)
s.clear()  # Vacía el set

colores = {"rojo", "verde", "azul"}
colores.add("amarillo")
colores.add("rojo")  # No se añadirá porque ya existe
print(type(colores))

# OPERADORES EN LOS SETS
A = {1, 2, 3}
B = {3, 4, 5}
# Unión
print(A | B)  # {1, 2, 3, 4, 5} OR
print(A.union(B))
# Intersección AND
print(A & B)  # {3}
print(A.intersection(B))
# Diferencia A AND NOT B
print(A - B)  # {1, 2}
print(A.difference(B))
# Diferencia simétrica (XOR)
print(A ^ B)  # {1, 2, 4, 5}
print(A.symmetric_difference(B))

z = {1, 2, 3, 10, 5, 7}

# Ejemplo de salida: Elemento eliminado: 1, conjunto restante: {2, 3, 5, 7, 10}
# No veo que elimine uno al azar !!
contador = 0
while contador < 3:
  eliminado = z.pop()
  print(f"Elemento eliminado: {eliminado}, conjunto restante: {z}")
  contador += 1
  print("paso", contador, "de 3")
