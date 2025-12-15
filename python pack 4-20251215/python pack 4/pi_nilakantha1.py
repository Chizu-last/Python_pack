"""
Calcolo del valore approssimato di pi greco con la formula di Nilakantha.
"""
n = 100  # int(input("Numero di termini della serie? "))
pi = 3
i = 1

while i <= n:
    item = 1 / (i * (i + 1) * (i + i + 1))
    
    if i % 2 == 1:
        pi += item  # I termini di posizione dispari (il primo, il terzo ecc.) si sommano
    else:
        pi -= item
    
    i += 1

print(pi)
    