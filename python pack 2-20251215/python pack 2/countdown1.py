"""
Contare da n a 1, dove n è un numero intero inserito dall'utente.
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-02
"""
# Input
n = int(input("Numero? "))

# Elaborazione/output
# Soluzione 1: mantengo il valore di n
i = n

while i > 0:
    print(i)
    i = i - 1  # i -= 1, sottraggo 1 a n

print("-" * 20)

# Soluzione 1: NON mantengo il valore di n
while n > 0:
    print(n)
    n = n - 1  # n -= 1, sottraggo 1 a n