# Función pura: no modifica el estado externo de la función
# asegura la INMUTABILIDAD de las variables declaradas

mi_lista = [1, 2, 3]


def añadir_numero_puro(lista_original, numero):
    nueva_lista = (
        lista_original.copy()
    )  # Creamos una copia para no modificar la original
    nueva_lista.append(numero)
    return nueva_lista  # Devolvemos una NUEVA lista


nueva_version_lista = añadir_numero_puro(mi_lista, 4)
print("Lista original:", mi_lista)  # Salida: Lista original: [1, 2, 3]
print("Nueva lista:", nueva_version_lista)  # Salida: Nueva lista: [1, 2, 3, 4]
