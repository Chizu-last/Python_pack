"""
Dati tre valori a, b, e c dei coefficienti di un'equazione di un'equazione di secondo grado
calcola le radici corrispondenti oppure scrive che non esistono nel campo dei numeri reali
"""

__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2020-11-23"

import math

a = float(input("a? "))
b = float(input("b? "))
c = float(input("c? "))

# delta = b * b - 4 * a * c
delta = b**2 - 4*a*c

if delta >= 0:
    # Radici reali

    if delta > 0:
        # Due radici reali distinte
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
    else:  # Equivale a: elif delta == 0:
        # Due radici reali coincidenti
        x1 = x2 = -b / (2 * a)

    print("x1 =", x1)
    print("x2 =", x2)
else:  # Equivale a: elif delta < 0:
    # Radici non reali
    print("Radici non reali")
