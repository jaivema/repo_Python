# TRY/EXCEPT
# Intentamos (try) ejecutar código "peligroso" y capturamos (except)
# errores específicos si ocurren.

# Ejemplo: Entrada inválida
edad_str = input("Introduce tu edad: ")

try:
    edad_int = int(edad_str)
    print(f"Tu edad es {edad_int}.")
except ValueError:
    # Se ejecuta si int() falla (ej. si el usuario introdujo texto)
    print("Error: Por favor, introduce un número válido.")

print("El programa continúa ejecutándose...")