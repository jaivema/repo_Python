# pylint: disable=all

distance_mi = 3
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = False

# Cuando distance_mi es un valor falso, el programa debe imprimir False.
if not distance_mi:
    print(False)

#  Cuando la distancia es 1 milla o menos y no está lloviendo, el programa debe imprimir True.
elif distance_mi <= 1 and not is_raining:
    print(True)

#  Cuando la distancia está entre 1 milla (excluida) y 6 millas (incluidas), hay una bicicleta disponible y no está lloviendo, el programa debe imprimir True.
elif (distance_mi > 1 and distance_mi <= 6) and has_bike and not is_raining:
    print(True)

# Cuando la distancia es mayor a 6 millas y hay una app de viaje compartido disponible, el programa debe imprimir True.
elif distance_mi > 6 and has_ride_share_app:
    print(True)

# Cuando la distancia es mayor a 6 millas y hay un coche disponible, el programa debe imprimir True.
elif distance_mi > 6 and has_car:
    print(True)

# Cuando la distancia es 1 milla o menos y está lloviendo, el programa debería imprimir False.
# Cuando la distancia está entre 1 milla (excluida) y 6 millas (incluida), y está lloviendo sin bicicleta, el programa debería imprimir False.
# Cuando la distancia está entre 1 milla (excluida) y 6 millas (incluidas), no está lloviendo pero no hay bicicleta disponible, el programa debería imprimir False.
# Cuando la distancia es mayor a 6 millas y no hay ni un coche ni una app de viaje compartido disponible, el programa debe imprimir False.
else:
    print(False)