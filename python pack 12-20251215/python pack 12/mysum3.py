"""
Implementazione della somma di due numeri.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2025-12-10"

def mysum(a: float, b: float) -> float:
    """Somma i numeri a e b.

    >>> mysum(3.5, 7)
    10.5
    >>> mysum(4, -7)
    -3
    """
    return a + b

import doctest
doctest.testmod(verbose=True)

mysum(3, 8)