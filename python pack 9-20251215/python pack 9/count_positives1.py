"""
Conta i valori positivi tra n valori inseriti dall'utente.
Anche n è inserito dall'utente.
"""
n = int(input("Numero valori? "))

count = 0
i = 1

while i <= n:
    value = int(input("Valore? "))
    
    if value > 0:
        count = count + 1
    
    i = i + 1

print("I valori positivi sono:", count)
