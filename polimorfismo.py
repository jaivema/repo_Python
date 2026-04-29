# Clase Base (Padre)
from clases import Libro
from herencia import ItemBiblioteca

# Clase Hija que Sobrescribe un método
class DVD(ItemBiblioteca):
 def __init__(self, titulo, director):
  super().__init__(titulo)
  self.director = director

 #  Sobrescritura (Overriding) del método prestar
 def prestar(self):
  print(f"Verificando si el DVD '{self.titulo}' tiene rayones...")

  # Llamamos al método original del padre después de nuestra lógica
  super().prestar()

# Uso Polimórfico
items = [
 Libro("Libro A", "Autor A"),
 DVD("Pelicula B", "Director B")
]
# Iteramos y llamamos al mismo método 'prestar' en todos
for item in items:
 item.prestar()
 print("-" * 10)