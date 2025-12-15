"""
File: power1.py
Calcola a elevato a b senza utilizzare l'operatore
di elevamento a potenza.
"""
def power(a, b):
    result = 1
    
    for _ in range(b):  # Ripeti b volte
        result *= a
    
    return result

print(power(3, 4))

