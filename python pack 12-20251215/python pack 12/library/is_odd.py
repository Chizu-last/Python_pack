"""
File: is_odd.py
Controlla se un numero intero è pari o dispari.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2025-12-10"

def is_odd(n: int) -> bool:
    """Controlla se un numero intero è pari o dispari.
    
    >>> is_odd(3)
    True
    >>> is_odd(10)
    False
    """
    return n % 2 == 1

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
    
