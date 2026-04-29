"""Módulo para gestionar libros y su préstamo."""

class Libro:
    """Clase que representa un libro con funcionalidad de préstamo y devolución."""

    # El Constructor
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.prestado = False

    def prestar(self):
        """Método para prestar el libro."""
        if self.prestado:
            print(f"Error: '{self.titulo}' ya está prestado")
        else:
            self.prestado = True
            print(f"'{self.titulo}' ha sido prestado")

    def devolver(self):
        """Método para devolver el libro."""
        if not self.prestado:
            print(f"Error: '{self.titulo}' no estaba prestado")
        else:
            self.prestado = False
            print(f"'{self.titulo}' ha sido devuelto")


if __name__ == "__main__":
    # Creando instancias
    libro_1 = Libro("Cien Años de Soledad", "Gabriel García Márquez")
    libro_2 = Libro("El Quijote", "Cervantes")

    print(libro_1.titulo, libro_1.autor)
    print(libro_2.titulo, libro_2.autor)

    libro_1.prestar()
    libro_1.prestar()
    libro_1.devolver()
    libro_1.devolver()
