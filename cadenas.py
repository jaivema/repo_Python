# pylint: disable=missing-module-docstring, missing-function-docstring, missing-class-docstring, invalid-name

rol = "Desarrollador"
empresa = "BIG school"

#Forma antigua
mensaje = "Mi rol es " + rol + " en " + empresa 
print(mensaje)

#Forma moderna
mensaje_moderno = f"Mi rol es {rol} en {empresa}"
print(mensaje_moderno)


print(f"El resultado de 2 + 3 es {2+3}")

# En el ejemplo a continuación, 
# la división comienza en el índice 0, 
# se detiene antes del 9, 
# extrae cada segundo carácter:

my_str = 'Hello world'
print(my_str[0:9:2])  # Hlowr

# Se pueden invertir las cadenas omitiendo INICIO y FIN,
# y cambiando el paso a -1:
my_str = 'Hello world'
print(my_str[::-1]) # dlrow olleH


# STRIP (ELIMINAR ESPACIOS EN BLANCO)
my_str = '  hello world  '
trimmed_my_str = my_str.strip("l")
print("strip()", trimmed_my_str)  # "hello world"



# TITLE
my_str = '  hello world  '
title_case_my_str = my_str.title()
print("title", title_case_my_str)  # Hello World