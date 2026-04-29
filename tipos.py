print("################################")

alumnos = 50

media = 25.676

print(type(alumnos))
print(type(media))

asignatura = "Fundamentos"

print(type(asignatura))

vacaciones = True

print(type(vacaciones))

none = None
print(type(None))

# TUPLAS 
# : son inmuables, no se pueden modificar una vez creadas
coordenadas = (10.29, 60.1, 41.4)
print(type(coordenadas))

# SETS
# : son colecciones de elementos únicos, no permiten duplicados (simplemente se ignoran sin producir error)
colores = {"rojo", "verde", "azul"}
colores.add("amarillo")
colores.add("rojo")  # No se añadirá porque ya existe
print(type(colores))
