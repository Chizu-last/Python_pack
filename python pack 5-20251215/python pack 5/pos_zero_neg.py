"""chiede all’utente di inserire un numero e stampa se è positivo, zero o negativo"""
numero = eval(input("Numero: "))

# Prima versione con elif
if numero > 0:
    print("Positivo")
elif numero < 0:    
    print("Negativo")
else:
    print("Zero")
    
# Seconda versione senza elif
if numero > 0:
    print("Positivo")
else:
    if numero < 0:    
        print("Negativo")
    else:
        print("Zero")
    
print("Fine")
