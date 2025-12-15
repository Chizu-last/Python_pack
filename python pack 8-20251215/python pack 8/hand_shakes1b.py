"""
Crea un programma Python, che conti le strette di mano
tra n convitati a una festa
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-12"

# Input
n = int(input("Numero degli invitati? "))

# Elaborazione
num_of_shakes = 0  # Totalizzatore, è un sommatore
i = 1  # Indice, che passa in rassegna gli invitati

while i <= n:
    num_of_shakes = num_of_shakes + (i - 1)
    i = i + 1

# Output
print("Numero di strette di mano:", num_of_shakes)
