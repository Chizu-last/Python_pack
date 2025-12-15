"""
Crea un programma Python, opportunamente commentato, per l'implementazione dell'algoritmo che risolve il seguente problema:
Chiede all'utente di inserire un valore di temperatura e una lettera che indica il tipo di scala utilizzata ("C", "F", "K") e la tipologia di conversione richiesta ("C", "F", "K") ed effettua l'operazione di conversione. Es. :
Se l'utente inserisce 37 poi "C" e infine "F"  
il sistema stampa: 98,6
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-05"

# Input
value = float(input("Temperatura? "))
from_scale = input('Scala di partenza ("C", "F", "K")? ')
to_scale = input('Scala di arrivo ("C", "F", "K")? ')

# Elaborazione
if from_scale == "C" and to_scale == "F":
    result = value * 9 / 5 + 32
elif from_scale == "F" and to_scale == "C":
    result = (value - 32) * 5 / 9
elif from_scale == "C" and to_scale == "K":
    result = value + 273.15
elif from_scale == "K" and to_scale == "F":
    result = value - 273.15


# Output
print(result, "° ", to_scale, sep="")
