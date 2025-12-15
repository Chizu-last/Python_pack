"""Programma per vedere se un numero è > 0, == 0 oppure < 0.
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-02
"""
n = int(input("Numero? "))

if n > 0:
    print("Positivo")
else:
    if n < 0:
        print("Negativo")
    else:
        print("Zero")