"""Calcola l'interesse semplice.
Es. Dati seguenti dati: capitale iniziale, interesse annuo, periodo in anni
calcola il montante finale:
@author maurizio.boscaini@gmail.com
@version 0.1 2018-11-09
"""
debug = True

if debug:
    capitale = 100
    tasso = 5
    anni = 7
else:
    capitale = float(input("Capitale? "))
    tasso = float(input("Tasso (%)? "))
    anni = int(input("Periodo (in anni)? "))    

interesse_maturato = capitale * tasso / 100 * anni
montante = capitale + interesse_maturato
print("Montante =", montante)
