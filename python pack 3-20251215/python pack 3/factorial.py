"""
Calcola il fattoriale di n, dove n è un numero intero inserito dall'utente.
File: factorial.py
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-09
"""
# Input
n = int(input("Numero? "))

# Elaborazione/output
result = 1
i = 1

while i <= n:
    result = result * i
    i = i + 1

print(result)
