"""Calcola l'interesse composto
@author maurizio.boscaini@gmail.com
@version 1.0 2019-11-14
"""
# Input
capitale = eval(input("Capitale? "))
n_anni = eval(input("Anni? "))
tasso = eval(input("Tasso (%)? "))

# Elaborazione
capitale_finale = capitale * (1 + tasso / 100) ** n_anni 

# Output
print("Capitale finale:", capitale_finale)


