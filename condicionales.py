temperatura = 25

if temperatura >= 25:
    print("Hace calor")
    print("Encendiendo el aire acondicionado")

print("Fin")

# Grade rating
nota_str = input ("Nota del alumno del CERO al CIEN: ")
nota = int(nota_str)

if nota == 100:
    print("AA (Sobresaliente)")
elif nota >= 90:
    print("A (Excelente)")
elif nota >= 70:
    print("B (Notable)")
elif nota >= 50:
    print("c (Aprobado)")
else:
    print("D (Suspenso)")
    
# evaluando un valor booleando
is_citizen = True
age = 25

if is_citizen:
    if age >= 18:
        print('You are eligible to vote') # puedes votar
else:
    print('You are not eligible to vote')