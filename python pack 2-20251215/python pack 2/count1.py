"""
Contare da 1 a n, dove n è un numero intero inserito dall'utente.
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-02
"""
# Input
n = int(input("Numero? "))

# Elaborazione/output
i = 1

while i <= n:  # Fin tanto che i è minore o uguale di n
    print(i)
    i = i + 1  # i += 1 (aggiungi 1 ad i)
    