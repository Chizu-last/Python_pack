"""
Somma in numeri da 1 a n, dove n è un numero intero inserito dall'utente.
File: sum_integers.py
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-09
"""
# Input
n = int(input("Numero? "))

# Elaborazione/output
_sum = 0
i = 1

while i <= n:
    _sum = _sum + i
    i = i + 1

print(_sum)
