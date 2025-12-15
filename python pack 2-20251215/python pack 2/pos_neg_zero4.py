"""Programma per vedere se un numero è > 0, == 0 oppure < 0.
Distingue input, elaborazione e output
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-08
"""
# Input
n = int(input("Numero? "))

# Elaborazione
if n > 0:
    result = "Positivo"
elif n < 0:
    result = "Negativo"
else:
    result = "Zero"
    
# Output
print(result)