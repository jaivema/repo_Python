edad_str = input("¿Cuál es tu edad? ")

# print(f"· El próximo año temdrás {edad +1}")
# TypeError: can only concatenate str (not "int") to str
# no se puede sumar str + 1. Debes hacer casting

edad_int = int(edad_str)
print(f"· El próximo año temdrás {edad_int +1}")


