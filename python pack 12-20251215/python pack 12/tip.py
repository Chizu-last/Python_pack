"""
File: tip.py
Programma che calcola la mancia, tenendo che deve essere un numero pari.
Se è dispari, passa al numero successivo (che è pari, ovviamente).
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2025-12-10"

from library.is_odd import is_odd

def calculate_tip(tip: float) -> float:
    """Calcola la mancia, tenendo che deve essere un numero pari.
    Se è dispari, passa al numero successivo (che è pari, ovviamente).
    
    >>> calculate_tip(33)
    34
    >>> calculate_tip(34)
    34
    """
    if is_odd(tip):
        tip = tip + 1
    return tip

if __name__ == "__main__":
    tip = int(input("Quanto vuoi dare di mancia? "))
    print(f"La mancia è di {calculate_tip(tip)}€")
