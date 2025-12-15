"""
Docstring del modulo (ovvero del file Python)
Calcolo dell'area di un trapezio con TDD = Test Driven Development.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "0.1 2025-12-09"

def trapezoid_area(base1: float, base2: float, height: float) -> float:
    """
    Docstring della funzione.
    Descrizione della funzione:
    Calcola l'area del trapezio specificato.
    Test automatici per doctest:
    
    >>> trapezoid_area(6, 4, 3)
    15.0
    >>> trapezoid_area(4, 8, 2)
    12.0
    >>> trapezoid_area(4, 8, 0)
    0.0
    """
    return (base1 + base2) * height / 2  # Formula per il calcolo dell'area di un trapezio
    
import doctest
doctest.testmod(verbose=True)