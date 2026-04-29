
import unittest
from calculadora import sumar # Importamos la función que queremos probar

class TestCalculadora(unittest.TestCase):
    
    def test_sumar_numeros_positivos(self):
        """Prueba la suma de dos números positivos."""
        resultado = sumar(5, 10)
        self.assertEqual(resultado, 15)

    def test_caso_con_bug(self):
        """Prueba el caso específico que sabemos que tiene un bug."""
        resultado = sumar(2, 2)
        self.assertEqual(resultado, 4) # Esta aserción fallará
        