"""
Crea un programma Python, opportunamente commentato,
per l'implementazione dell'algoritmo che che stampa i numeri da n a 1,
dove n è inserito dall'utente: utilizza il ciclo for.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2021-12-10"

n = int(input("Numero? "))

for i in range(n, 0, -1):
    print(i)