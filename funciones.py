def saludar(nombre):
    """Esta función saluda a una persona."""  # Esto es un docstring, explica la función
    mensaje = f"Hola, {nombre}. ¡Bienvenido al curso!"
    return mensaje


saludo = saludar("Brais")
print(saludo)

# Parámetros con valores por defecto (si no se proporcionan al llamar a la función).
def calcular_impuesto(precio_base, tasa=0.21):
    impuesto = precio_base * tasa
    return impuesto

# Usando el valor por defecto (21%)
print(calcular_impuesto(1000))

# Usando un valor específico (10%)
print(calcular_impuesto(1000, tasa=0.10))
