# Clase Base (Padre)
class ItemBiblioteca:
    def __init__(self, titulo):
        self.titulo = titulo
        self.esta_prestado = False

    def prestar(self):
        self.esta_prestado = True
        # ... (lógica de prestado)
        print(f"Item '{self.titulo}' prestado.")

    def devolver(self):
        self.esta_prestado = False
        # ... (lógica de devolución)
        print(f"Item '{self.titulo}' devuelto.")

# Clase Hija (Hereda de ItemBiblioteca)
class Libro(ItemBiblioteca):
    # Libro tiene todo lo de ItemBiblioteca, más lo específico
    def __init__(self, titulo, autor):

        # Llamamos al constructor del padre usando super()
        super().__init__(titulo)
        self.autor = autor  # Atributo específico de Libro

# Clase Hija (Hereda de ItemBiblioteca)
class Revista(ItemBiblioteca):
    def __init__(self, titulo, numero_edicion):
        super().__init__(titulo)
        self.numero_edicion = numero_edicion


# Uso
libro = Libro("Dune", "Frank Herbert")
revista = Revista("Wired", 305)
libro.prestar()  # Método heredado de ItemBiblioteca
revista.prestar()  # Método heredado de ItemBiblioteca
