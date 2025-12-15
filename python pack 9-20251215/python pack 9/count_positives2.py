"""
Conta i valori positivi tra n valori inseriti dall'utente.
Anche n è inserito dall'utente.
"""
# Input
n = int(input("Numero valori? "))

# Elaborazione/input
count = 0

for i in range(1, n + 1):
    value = int(input("Valore? "))
    
    if value > 0:
        count = count + 1

# Output
print("I valori positivi sono:", count)
