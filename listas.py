lenguajes = ["Python", "Java", "C#", "JavaScript"]
print(lenguajes[0])  # Output: Python
print(lenguajes[2])  # Output: C#

# Índices negativos acceden desde el final
print(lenguajes[-1])  # Output: JavaScript
lenguajes.append("Go")  # Agrega el elemento al final de la lista
lenguajes.remove("Java")  # Elimina el elemento de la lista

# Recorrer lista
print("\nLenguajes a aprender:")
for lenguaje in lenguajes:
  print(f"- {lenguaje}")
