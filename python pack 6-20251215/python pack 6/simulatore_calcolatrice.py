"""
Simula una calcolatrice, restituendo il risultato, calcolato con eval(), dell'espressione fornita. 
Per es.

Espressione? 3 + 4
3 + 4 = 7

Espressione? 4 * 7 + (2 ** 8)
4 * 7 + (2 ** 8) = 284
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2020-11-23"

espressione = input("Espressione? ")
print(espressione, "=", eval(espressione))

