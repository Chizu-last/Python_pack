"""
Crea un programma Python, opportunamente commentato,
per l'implementazione dell'algoritmo che stampa i numeri da 1 a n,
dove n è inserito dall'utente: utilizza il ciclo for.

@author maurizio.boscaini@marconiverona.edu.it
@version 1.0 2021-12-10
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2021-12-10"

n = 10  # int(input("Numero? "))

for i in range(1, n + 1):
    print(i, end=" ")

print("Fine")
