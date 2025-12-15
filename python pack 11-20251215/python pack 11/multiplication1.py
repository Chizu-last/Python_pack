"""
File: multiplication1.py
Calcola il prodotto di due numeri a e b senza utilizzare l'operatore
di moltiplicazione.
"""
def mult(a, b):
    result = 0
    
    for _ in range(b):  # Ripeti b volte
        result += a
    
    return result

print(mult(3, 4))

