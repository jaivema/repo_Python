"""Utilidades para el módulo de procesamiento de texto."""

def contar_palabras(texto):
    """Cuenta el número de palabras en un string."""
    return len(texto.split())


def a_mayusculas(texto):
    """Convierte un string a mayúsculas."""
    return texto.upper()


def separacion(numero_guiones=1):
    """Imprimir una línea de separación"""

    linea_separacion = "-" * numero_guiones + "\n"
    return linea_separacion
