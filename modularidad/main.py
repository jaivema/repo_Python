# pylint:disable=invalid-name
"""Script principal para mostrar el uso de módulos."""


# Importamos nuestro módulo para poder usar sus funciones
import utilidades
# -----
# importar desde paquetes
from analizador import texto, matematicas
# ---
# Tambien es correcto con un alias [as]
# También es posible importar la función específica
# from analizador.texto import a_mayusculas as mayusculas ?
# -----

separacion = utilidades.separacion

# EJEMPLO CON MÓDULO UTILIDADES
# Para usar una función del módulo, usamos la sintaxis: nombre_modulo.nombre_funcion
mi_frase = "La modularidad es la clave del software profesional."
total_palabras = utilidades.contar_palabras(mi_frase)
frase_mayusculas = utilidades.a_mayusculas(mi_frase)


print(separacion())
print("Mis analiíticas de documentacion.")
print(separacion(40))
print(f"El texto tiene {total_palabras} palabras.")
print(f"En mayúsculas: {frase_mayusculas}")
print(separacion(40))

# OTRO EJEMPLO CON LOS MÓDULOS DEL PAQUETE ANALIZADOR
# Usamos la sintaxis: nombre_modulo.nombre_funcion
mi_frase = "Organizar el código en paquetes es una buena práctica."
palabras = matematicas.contar_palabras(mi_frase)
mayusculas = texto.a_mayusculas(mi_frase)


print(f"Número de palabras: {palabras}")
print(f"Texto transformado: {mayusculas}")
print(separacion())
