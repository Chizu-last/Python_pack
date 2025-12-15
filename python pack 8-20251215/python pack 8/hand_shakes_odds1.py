"""
Crea un programma Python, che conti le strette di mano
tra n convitati a una festa, ma solo quelli che arrivano quando ci sono
già un numero di presenti dispari stringono.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-12"

# Input
n = int(input("Numero degli invitati? "))

# Elaborazione
num_of_shakes = 0  # Totalizzatore, è un sommatore
i = 1  # Indice, che passa in rassegna gli invitati

while i <= n:
    num_of_presents = i - 1
    
    if num_of_presents % 2 != 0:  # Se il numero dei presenti è dispari
        num_of_shakes = num_of_shakes + num_of_presents
        print(i - 1, num_of_shakes)
    i = i + 1

# Output
print("Numero di strette di mano:", num_of_shakes)
