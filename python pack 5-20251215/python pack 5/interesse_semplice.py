"""Calcola l'interesse semplice.
Es. Dati seguenti dati: capitale iniziale, interesse annuo, periodo in anni
calcola il montante finale:
@author maurizio.boscaini@gmail.com
@version 0.1 2018-11-09
"""
capitale = 100 # float(input("Capitale? "))
tasso = 5 # float(input("Tasso (%)? "))
anni = 7 # int(input("Periodo (in anni)? "))

interesse_maturato = capitale * tasso / 100 * anni
montante = capitale + interesse_maturato
print("Montante =", montante)
