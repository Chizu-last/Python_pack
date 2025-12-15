"""
Completa il codice per stampare se le soluzioni di un'equazione di secondo grado dove i coefficienti a, b e c sono float inseriti dall'utente sono "Soluzioni reali" o "Soluzioni immaginarie".

Quindi, se l'equazione ha soluzioni nel campo dei numeri reali, il programma stampa "Soluzioni reali", altrimenti stampa "Soluzioni immaginarie".
"""

# Input
a = float(input())
b = float(input())
c = float(input())

# Processing
delta = b * b - 4 * a * c

if delta >= 0:
    result = "Soluzioni reali"
else:
    result = "Soluzioni immaginarie"

# Output
print(result)
