# DICCIONARIOS o MAPS: colección de pares clave-valor
estudiante = {
    "nombre": "Jaime",
    "edad": 28,
    "curso": "Máster en desarrollo con IA",
    "esta_activo": True,
}
# se accede a los valores usando su clave, no un índice numérico

print(f"El estudiante {estudiante['nombre']} tiene {estudiante['edad']} años.")

# Para iterar sobre un diccionario, usamos el método .items(),
# que nos devuelve la CLAVE y el VALOR en cada iteración.

print("\nDetalles del estudiante:")
for clave, valor in estudiante.items():

    # .capitalize() pone la primera letra en mayúscula
    print(f"{clave.capitalize()}: {valor}")
